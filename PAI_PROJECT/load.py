"""LOAD: write the clean data into SQLite and a CSV file."""
import logging
import sqlite3
from pathlib import Path

import pandas as pd

DB_PATH = "countries.db"
CSV_PATH = Path("data/countries_clean.csv")
log = logging.getLogger(__name__)


def load(df: pd.DataFrame) -> None:
    CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CSV_PATH, index=False)
    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql("countries", conn, if_exists="replace", index=False)
        count = conn.execute("SELECT COUNT(*) FROM countries").fetchone()[0]
    log.info("Saved %d rows to %s and to table 'countries' in %s", count, CSV_PATH, DB_PATH)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    from transform import transform
    load(transform())