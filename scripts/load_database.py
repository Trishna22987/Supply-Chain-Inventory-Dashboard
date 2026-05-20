import sqlite3

import pandas as pd

from config import DATABASE_FILE, PROCESSED_DATA_FILE, SQL_DIR


def run_sql_file(connection, sql_file):
    with open(sql_file, "r", encoding="utf-8") as file:
        connection.executescript(file.read())


def load_database():
    if not PROCESSED_DATA_FILE.exists():
        raise FileNotFoundError(
            f"Processed dataset not found: {PROCESSED_DATA_FILE}\n"
            "Run: python scripts/prepare_data.py"
        )

    DATABASE_FILE.parent.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(PROCESSED_DATA_FILE)

    with sqlite3.connect(DATABASE_FILE) as connection:
        run_sql_file(connection, SQL_DIR / "schema.sql")
        df.to_sql("inventory_fact", connection, if_exists="append", index=False)
        run_sql_file(connection, SQL_DIR / "views.sql")

    return len(df)


if __name__ == "__main__":
    rows = load_database()
    print(f"Loaded {rows:,} rows -> {DATABASE_FILE}")
