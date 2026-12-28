"""Clean NAV history and calculate daily returns."""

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
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    df = df.sort_values(by=["amfi_code", "date"])
    df = df.drop_duplicates(subset=["amfi_code", "date"])
    df["nav"] = df.groupby("amfi_code")["nav"].ffill()
    df = df[df["nav"] > 0].copy()
    df["daily_return"] = df.groupby("amfi_code")["nav"].pct_change()
    return df


def main():
    """Read the raw file, clean it and save the result."""
    df = pd.read_csv(RAW_DIR / "1788499983331-4389156d-02_nav_history.csv")
    logger.info("Input shape: %s", df.shape)
    result = clean(df)
    if result.empty:
        raise ValueError("Cleaning removed every row; output not written")
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    result.to_csv(PROCESSED_DIR / "clean_nav.csv", index=False)
    logger.info("Saved clean_nav.csv: %s", result.shape)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    main()
