import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def obtener_conexion():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode="require",
    )


def ejecutar_consulta(sql, parametros=None):
    conexion = None

    try:
        conexion = obtener_conexion()

        with conexion.cursor() as cursor:
            cursor.execute(sql, parametros)
            resultados = cursor.fetchall()

        return resultados

    except psycopg2.Error as error:
        print(f"Error al ejecutar la consulta: {error}")
        return None

    finally:
        if conexion is not None:
            conexion.close()


if __name__ == "__main__":
    try:
        conexion = obtener_conexion()

        with conexion.cursor() as cursor:
            cursor.execute("SELECT version();")
            version = cursor.fetchone()

        print("Conexion exitosa")
        print(version[0])

        conexion.close()

    except psycopg2.Error as error:
        print(f"No se pudo conectar a PostgreSQL: {error}")
