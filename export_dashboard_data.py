"""Export database tables and cleaned files for Power BI."""

import logging
import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
DB_PATH = BASE_DIR / "mf_analytics.db"
OUTPUT_DIR = BASE_DIR / "dashboard" / "powerbi_data"
TABLES = ["dim_fund", "fact_nav", "fact_transactions", "fact_performance", "fact_aum"]
CLEAN_FILES = [
    "clean_aum.csv",
    "clean_nav.csv",
    "clean_performance.csv",
    "clean_transactions.csv",
    "clean_holdings.csv",
]

logger = logging.getLogger(__name__)


def main():
    """Write every table and cleaned file to dashboard/powerbi_data."""
    if not DB_PATH.is_file():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with closing(
        sqlite3.connect(f"{DB_PATH.as_uri()}?mode=ro", uri=True)
    ) as connection:
        for table in TABLES:
            df = pd.read_sql_query(f"SELECT * FROM {table}", connection)
            df.to_csv(OUTPUT_DIR / f"{table}.csv", index=False)
            logger.info("Exported %s: %d rows", table, len(df))
    for filename in CLEAN_FILES:
        source = PROCESSED_DIR / filename
        if not source.is_file():
            logger.warning("File not found: %s", filename)
            continue
        pd.read_csv(source).to_csv(OUTPUT_DIR / filename, index=False)
        logger.info("Copied %s", filename)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    main()
