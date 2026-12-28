"""Load cleaned datasets into the SQLite star schema.

Existing rows are replaced inside one transaction, so reruns never duplicate.
"""

import logging
import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, event

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
DB_PATH = BASE_DIR / "mf_analytics.db"
SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"
COLUMNS = {
    "fact_nav": ["amfi_code", "date", "nav", "daily_return"],
    "fact_transactions": [
        "investor_id",
        "transaction_date",
        "amfi_code",
        "transaction_type",
        "amount_inr",
        "state",
        "city",
        "city_tier",
        "age_group",
        "gender",
        "annual_income_lakh",
        "payment_mode",
        "kyc_status",
    ],
    "fact_performance": [
        "amfi_code",
        "return_1yr_pct",
        "return_3yr_pct",
        "return_5yr_pct",
        "benchmark_3yr_pct",
        "alpha",
        "beta",
        "sharpe_ratio",
        "sortino_ratio",
        "std_dev_ann_pct",
        "max_drawdown_pct",
        "aum_crore",
        "expense_ratio_pct",
        "morningstar_rating",
    ],
    "fact_aum": ["date", "fund_house", "aum_lakh_crore", "aum_crore", "num_schemes"],
}

logger = logging.getLogger(__name__)


def build_tables():
    """Read the input files and select the columns for each table."""
    fund = pd.read_csv(RAW_DIR / "1788499983024-b042c300-01_fund_master.csv")
    sources = {
        "fact_nav": "clean_nav.csv",
        "fact_transactions": "clean_transactions.csv",
        "fact_performance": "clean_performance.csv",
        "fact_aum": "clean_aum.csv",
    }
    dim_columns = ["amfi_code", "scheme_name", "fund_house", "category", "plan"]
    tables = {
        "dim_fund": fund[dim_columns + ["risk_category"]].rename(
            columns={"risk_category": "risk_grade"}
        )
    }
    for table, filename in sources.items():
        tables[table] = pd.read_csv(PROCESSED_DIR / filename)[COLUMNS[table]]
    return tables


def validate(tables):
    """Raise ValueError if keys are invalid or a table is empty."""
    codes = tables["dim_fund"]["amfi_code"]
    if codes.isna().any() or not codes.is_unique:
        raise ValueError("dim_fund.amfi_code must be present and unique")
    for name, df in tables.items():
        if df.empty:
            raise ValueError(f"{name} is empty")
        if "amfi_code" in df:
            missing = set(df["amfi_code"].dropna()) - set(codes)
            if missing:
                raise ValueError(
                    f"{name} has unknown AMFI codes: {sorted(missing)[:10]}"
                )


def create_schema():
    """Create tables and indexes if they do not exist."""
    with closing(sqlite3.connect(DB_PATH)) as connection:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))


def enable_foreign_keys(dbapi_connection, _record):
    """Switch on SQLite foreign key enforcement."""
    dbapi_connection.execute("PRAGMA foreign_keys=ON")


def main():
    """Validate the data, then replace the database contents."""
    tables = build_tables()
    validate(tables)
    create_schema()
    engine = create_engine(f"sqlite:///{DB_PATH}")
    event.listen(engine, "connect", enable_foreign_keys)
    try:
        with engine.begin() as connection:
            # Children are deleted before the dimension they reference.
            for name in reversed(list(tables)):
                connection.exec_driver_sql(f"DELETE FROM {name}")
            for name, df in tables.items():
                df.to_sql(name, connection, if_exists="append", index=False)
        with engine.connect() as connection:
            for name, df in tables.items():
                count = connection.exec_driver_sql(
                    f"SELECT COUNT(*) FROM {name}"
                ).scalar()
                if count != len(df):
                    raise RuntimeError(f"{name}: expected {len(df)}, found {count}")
                logger.info("%s: %d records", name, count)
    finally:
        engine.dispose()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    main()
