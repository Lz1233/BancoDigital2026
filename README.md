## 🏦 Proyecto Big Data – Gestión de Datos Bancarios con Python, MongoDB y GitHub

## 📘 Descripción General

Este proyecto tiene como objetivo enseñar a los estudiantes los conceptos fundamentales de Big Data, integrando herramientas modernas de desarrollo como Python, MongoDB, Git, y Visual Studio Code.

El proyecto simula un caso real del sector bancario, desde la creación y depuración de datos, hasta su almacenamiento en una base de datos NoSQL y visualización analítica, aplicando buenas prácticas de versionamiento con GitHub.

## 🚀 Fases del Proyecto

### 🧩 1. Preparación del entorno

### 📁 2. Generación y limpieza de datos

### 🍃 3. Almacenamiento en MongoDB

### 📊 4. Visualización de datos

## 🧠 Competencias a Desarrollar

- Dominio básico de Big Data y NoSQL.
- Manejo de Git y GitHub en proyectos colaborativos.
- Uso de Visual Studio Code como entorno profesional.
- Creación, limpieza y análisis de datos con Python, Pandas y Numpy.
- Conexión y manipulación de bases de datos MongoDB.
- Visualización de datos usando Matplotlib.

## 🗂️ Estructura del Proyecto

```bash
BanacoDigital_2026/
│
├── data/
│   └── bancos.csv
│   └── base.csv
│
├── database/
│   └── bancos_clean.csv
│
├── docs/
│   └── cuentas_por_tipo.png
│   └── distribucion_saldos.png
│   └── promedio_saldo_sucursal.png
│
├── scripts/
│   └── 1_Create_files.ipynb
│   └── 2_Create_base_files.ipynb
│   └── 3_Random_data_banco.ipynb
│   └── 4_ETL_bank.ipynb
│   └── 5_Integrated_NoSQL.ipynb
│   └── 6_Visualization_report.ipynb
│
├── main.ipynb
├── README.md
```

## 🧰 Requisitos

1. Python 3.10+
2. MongoDB local en ejecución. Para la migración, también necesitas un clúster de MongoDB Atlas.
3. Visual Studio Code con extensiones:
- Python
- MongoDB for VS Code
- GitLens

## ☁️ Migrar de MongoDB local a Atlas

La fase 5 copia los documentos de `Bank_2026.prestamos` a la misma base y colección en Atlas. La carga conserva los `_id` y se puede volver a ejecutar si se interrumpe. Mantén la colección de origen sin cambios durante la copia.

1. En Atlas, autoriza tu IP en **Database & Network Access** y usa un usuario de base de datos con lectura y escritura en `Bank_2026`. En tu clúster, abre **Connect → Drivers → Python** y copia la URI. [Conectar a un clúster Atlas](https://www.mongodb.com/docs/atlas/connect-to-database-deployment/)
2. En el archivo privado `.env` de la raíz, configura estas variables. Conserva tu URI local si ya la tienes y reemplaza los marcadores de la URI de Atlas. Codifica caracteres reservados de la contraseña, por ejemplo `@` como `%40`. [Formato de la URI](https://www.mongodb.com/docs/manual/reference/connection-string-formats/)

   ```dotenv
   MONGODB_TARGET=atlas
   MONGODB_URI=mongodb://localhost:27017/
   MONGODB_URI_ATLAS=mongodb+srv://<usuario>:<db_password>@cluster0.<id>.mongodb.net/
   ```

3. Con el kernel de Python del proyecto, ejecuta [la fase 5](scripts/5_Integrated_NoSQL.ipynb). La copia verifica que el conteo en Atlas coincida con el de MongoDB local. Puedes revisar el resultado en **Data Explorer → Bank_2026 → prestamos**.
4. Ejecuta [la fase 6](scripts/6_Visualization_report.ipynb) para generar los reportes con los datos de Atlas. En `main.ipynb`, la opción 7 ejecuta la migración y luego los reportes cuando el destino es Atlas.

Si al kernel le faltan dependencias, instala `python -m pip install pymongo python-dotenv pandas matplotlib seaborn`. Para volver al flujo local, cambia `MONGODB_TARGET=local` en `.env`.

## 🌐 Versionamiento

El control de versiones se realiza con Git.
Ejemplo de flujo de trabajo:

```bash
git checkout -b dev/data_cleaning
git add .
git commit -m "Limpieza de datos bancarios"
git merge dev/data_cleaning
git remote add origin url
git remote -v
git push origin main
```

## 👨‍🏫 Autor

Proyecto desarrollado aplicando conceptos de Big Data, Python y bases de datos NoSQL.
Gustavo Vilchez Rojas
Fecha: 07.12.2026
