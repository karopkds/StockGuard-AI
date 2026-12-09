import sqlite3
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent

db_path = project_dir / "data" / "stockguard.db"


def get_connection():

    connection = sqlite3.connect(db_path)

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection