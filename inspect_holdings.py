"""Print a quick profile of the raw holdings dataset."""

import logging
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

logger = logging.getLogger(__name__)


def main():
    """Print shape, types, sample rows and data quality counts."""
    df = pd.read_csv(RAW_DIR / "1788499982117-e3d6ab98-09_portfolio_holdings.csv")
    print("Shape:", df.shape)
    print(df.dtypes)
    print(df.head())
    print("Missing values:", df.isnull().sum(), sep="\n")
    print("Duplicate rows:", df.duplicated().sum())
    print(df.describe(include="all"))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    main()
