import sqlite3
from pathlib import Path

import pandas as pd


DATABASE_DIR = Path(__file__).resolve().parent
UPLOADED_DB_PATH = DATABASE_DIR / "uploaded.db"


def load_csv_to_database(file):
    """
    Load a CSV into SQLite in chunks to reduce memory usage.
    """

    if UPLOADED_DB_PATH.exists():
        UPLOADED_DB_PATH.unlink()

    connection = sqlite3.connect(UPLOADED_DB_PATH)

    try:
        first_chunk = True

        for chunk in pd.read_csv(
            file,
            chunksize=50000
        ):
            chunk.to_sql(
                "uploaded_data",
                connection,
                if_exists="replace" if first_chunk else "append",
                index=False
            )

            first_chunk = False

    finally:
        connection.close()

    return UPLOADED_DB_PATH


def get_uploaded_schema():
    """
    Get the schema of the uploaded dataset.
    """

    connection = sqlite3.connect(UPLOADED_DB_PATH)

    cursor = connection.cursor()

    cursor.execute("PRAGMA table_info(uploaded_data)")

    columns = cursor.fetchall()

    connection.close()

    schema = "Table: uploaded_data\nColumns:\n"

    for column in columns:

        column_name = column[1]
        data_type = column[2]

        schema += f"- {column_name} ({data_type})\n"

    return schema