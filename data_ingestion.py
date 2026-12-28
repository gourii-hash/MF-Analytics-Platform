"""Inspect every raw CSV file. No data is modified."""

import logging
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

logger = logging.getLogger(__name__)


def inspect(path):
    """Print the structure and potential anomalies of one CSV file."""
    df = pd.read_csv(path)
    print("\n" + "=" * 60 + f"\nDATASET: {path.name}\n" + "=" * 60)
    print("Shape:", df.shape)
    print(df.dtypes)
    print(df.head())
    print("Missing values:", df.isnull().sum(), sep="\n")
    print("Duplicate rows:", df.duplicated().sum())
    for col in df.select_dtypes(include="number").columns:
        q1, q3 = df[col].quantile([0.25, 0.75])
        spread = 1.5 * (q3 - q1)
        outliers = ((df[col] < q1 - spread) | (df[col] > q3 + spread)).sum()
        zeros = (df[col] == 0).sum()
        negatives = (df[col] < 0).sum()
        print(f"{col}: zeros={zeros}, negatives={negatives}, outliers={outliers}")
    for col in [c for c in df.columns if "date" in c.lower()]:
        dates = pd.to_datetime(
            df[col], errors="coerce", dayfirst=path.name.endswith("_NAV.csv")
        )
        future = (dates > pd.Timestamp.now()).sum()
        print(f"{col}: invalid={dates.isna().sum()}, future={future}")


def main():
    """Inspect all CSV files in data/raw."""
    files = sorted(RAW_DIR.glob("*.csv"))
    if not files:
        raise FileNotFoundError(f"No CSV files in {RAW_DIR}")
    logger.info("CSV files found: %d", len(files))
    for path in files:
        inspect(path)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    main()
