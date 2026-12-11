import os
from contextlib import contextmanager
from itertools import islice
from pathlib import Path

from bson import BSON
from dotenv import dotenv_values
from pymongo import MongoClient
from pymongo.errors import BulkWriteError


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATABASE_NAME = "Bank_2026"
COLLECTION_NAME = "prestamos"
BATCH_SIZE = 10_000


def _setting(name, default=None):
    if name in os.environ:
        return os.environ[name]
    return dotenv_values(PROJECT_ROOT / ".env").get(name, default)


def mongodb_target():
    target = (_setting("MONGODB_TARGET", "local") or "").strip().lower()
    if target not in {"local", "atlas"}:
        raise ValueError("MONGODB_TARGET debe ser local o atlas.")
    return target


@contextmanager
def open_collection(target):
    if target == "local":
        uri = _setting("MONGODB_URI") or "mongodb://localhost:27017/"
    elif target == "atlas":
        uri = _setting("MONGODB_URI_ATLAS")
        if not uri or not uri.startswith("mongodb+srv://") or "<" in uri or ">" in uri:
            raise ValueError("Configura MONGODB_URI_ATLAS con la URI de Atlas en el archivo .env.")
    else:
        raise ValueError("El destino de MongoDB debe ser local o atlas.")

    with MongoClient(uri, serverSelectionTimeoutMS=10_000) as client:
        client.admin.command("ping")
        yield client[DATABASE_NAME][COLLECTION_NAME]


def _insert_batch(destination, documents):
    try:
        destination.insert_many(documents, ordered=False)
    except BulkWriteError as exc:
        errors = exc.details["writeErrors"]
        if exc.details["writeConcernErrors"] or any(error["code"] != 11000 for error in errors):
            raise

        # Una copia reanudada puede encontrar documentos de lotes anteriores.
        duplicates = [documents[error["index"]] for error in errors]
        ids = [doc["_id"] for doc in duplicates]
        stored = {doc["_id"]: BSON.encode(doc) for doc in destination.find({"_id": {"$in": ids}})}
        for doc in duplicates:
            if stored.get(doc["_id"]) != BSON.encode(doc):
                raise RuntimeError(f"El documento con _id={doc['_id']} entra en conflicto con el destino.") from None


def copy_documents(source, destination):
    expected = source.count_documents({})
    if expected == 0:
        raise RuntimeError(f"La colección de origen {source.full_name} está vacía.")
    if destination.count_documents({}) > expected:
        raise RuntimeError("La colección de destino tiene más documentos que la de origen.")

    print(f"Documentos en origen: {expected:,}.", flush=True)
    copied = 0
    with source.find(batch_size=BATCH_SIZE) as cursor:
        while documents := list(islice(cursor, BATCH_SIZE)):
            _insert_batch(destination, documents)
            copied += len(documents)
            if copied % 50_000 == 0:
                print(f"Documentos procesados: {copied:,} de {expected:,}.", flush=True)

    source_count = source.count_documents({})
    destination_count = destination.count_documents({})
    if copied != expected or source_count != expected or destination_count != expected:
        raise RuntimeError(
            f"Los conteos no coinciden: origen inicial {expected:,}, origen final {source_count:,}, "
            f"procesados {copied:,}, destino {destination_count:,}."
        )
    return destination_count


def migrate_to_atlas():
    with open_collection("local") as source, open_collection("atlas") as destination:
        count = copy_documents(source, destination)
        print(f"Migración verificada: {count:,} documentos en Atlas ({destination.full_name}).")
