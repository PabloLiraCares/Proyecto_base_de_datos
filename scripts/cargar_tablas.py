import argparse
import re
from io import StringIO
from pathlib import Path

import pandas as pd
from psycopg2 import sql

from conexion_db import obtener_conexion


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"


def nombre_tabla(archivo):
    nombre = Path(archivo).stem.lower()
    return re.sub(r"_dataset$", "", nombre)


def leer_columnas(archivo):
    dataframe = pd.read_csv(
        archivo,
        dtype=str,
        keep_default_na=False,
        encoding="utf-8-sig",
        nrows=0,
    )
    columnas = [str(columna).strip() for columna in dataframe.columns]

    if not columnas:
        raise ValueError(f"El archivo esta vacio: {archivo.name}")

    if any(not columna for columna in columnas):
        raise ValueError(
            f"El archivo tiene columnas sin nombre: {archivo.name}")
    if len(columnas) != len(set(columnas)):
        raise ValueError(
            f"El archivo tiene columnas repetidas: {archivo.name}")
    return columnas


def crear_tabla(cursor, tabla, columnas, reemplazar):
    if reemplazar:
        cursor.execute(sql.SQL("DROP TABLE IF EXISTS {} CASCADE").format(
            sql.Identifier(tabla)))

    definicion = sql.SQL(", ").join(
        sql.SQL("{} TEXT").format(sql.Identifier(columna)) for columna in columnas
    )
    cursor.execute(
        sql.SQL("CREATE TABLE IF NOT EXISTS {} ({})").format(
            sql.Identifier(tabla), definicion
        )
    )


def cargar_archivo(cursor, archivo, tabla, columnas):
    dataframe = pd.read_csv(
        archivo,
        dtype=str,
        keep_default_na=False,
        encoding="utf-8-sig",
    )
    contenido = StringIO()
    dataframe.to_csv(contenido, index=False, header=True)
    contenido.seek(0)

    cursor.copy_expert(
        sql.SQL("COPY {} ({}) FROM STDIN WITH (FORMAT CSV, HEADER TRUE, NULL '')").format(
            sql.Identifier(tabla),
            sql.SQL(", ").join(sql.Identifier(columna)
                               for columna in columnas),
        ).as_string(cursor),
        contenido,
    )


def cargar_tablas(reemplazar=False):
    archivos = sorted(DATA_DIR.glob("*.csv"))
    if not archivos:
        raise FileNotFoundError(
            f"No se encontraron archivos CSV en {DATA_DIR}")

    conexion = obtener_conexion()
    try:
        with conexion:
            with conexion.cursor() as cursor:
                for archivo in archivos:
                    tabla = nombre_tabla(archivo.name)
                    columnas = leer_columnas(archivo)
                    crear_tabla(cursor, tabla, columnas, reemplazar)
                    if reemplazar:
                        cargar_archivo(cursor, archivo, tabla, columnas)
                    else:
                        cursor.execute(
                            sql.SQL("TRUNCATE TABLE {} ").format(
                                sql.Identifier(tabla))
                        )
                        cargar_archivo(cursor, archivo, tabla, columnas)
                    print(f"Cargada {archivo.name} -> {tabla}")
    finally:
        conexion.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Crea y carga las tablas desde data/*.csv")
    parser.add_argument(
        "--replace",
        action="store_true",
        help="Elimina y vuelve a crear las tablas antes de cargarlas",
    )
    argumentos = parser.parse_args()
    cargar_tablas(reemplazar=argumentos.replace)
    print("Carga completada correctamente")
