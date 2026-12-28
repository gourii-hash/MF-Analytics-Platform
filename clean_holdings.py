"""Clean portfolio holdings data."""

import logging
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

logger = logging.getLogger(__name__)


def clean(df):
    """Return a cleaned copy of the raw data."""
    df = df.copy()
    df["portfolio_date"] = pd.to_datetime(df["portfolio_date"], errors="coerce")
    df = df.drop_duplicates()
    numeric_columns = ["weight_pct", "market_value_cr", "current_price_inr"]
    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna()
    df = df[(df[numeric_columns] > 0).all(axis=1)].copy()
    for col in ["stock_symbol", "stock_name", "sector"]:
        df[col] = df[col].astype(str).str.strip()
    return df


def main():
    """Read the raw file, clean it and save the result."""
    df = pd.read_csv(RAW_DIR / "1788499982117-e3d6ab98-09_portfolio_holdings.csv")
    logger.info("Input shape: %s", df.shape)
    result = clean(df)
    if result.empty:
        raise ValueError("Cleaning removed every row; output not written")
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    result.to_csv(PROCESSED_DIR / "clean_holdings.csv", index=False)
    logger.info("Saved clean_holdings.csv: %s", result.shape)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    main()
