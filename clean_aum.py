"""Clean AUM data by fund house."""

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
    for col in ["aum_lakh_crore", "aum_crore", "num_schemes"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.drop_duplicates().dropna()
    df = df[(df["aum_crore"] > 0) & (df["num_schemes"] > 0)]
    df = df.sort_values(["date", "fund_house"])
    return df


def main():
    """Read the raw file, clean it and save the result."""
    df = pd.read_csv(RAW_DIR / "1788499984134-b0cbf625-03_aum_by_fund_house.csv")
    logger.info("Input shape: %s", df.shape)
    result = clean(df)
    if result.empty:
        raise ValueError("Cleaning removed every row; output not written")
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    result.to_csv(PROCESSED_DIR / "clean_aum.csv", index=False)
    logger.info("Saved clean_aum.csv: %s", result.shape)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    main()
