"""Clean investor transaction records."""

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
    df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")
    df["amount_inr"] = pd.to_numeric(df["amount_inr"], errors="coerce")
    df["transaction_type"] = (
        df["transaction_type"]
        .astype(str)
        .str.strip()
        .str.upper()
        .replace({"LUMPSUM": "Lumpsum", "REDEMPTION": "Redemption"})
    )
    df["kyc_status"] = df["kyc_status"].astype(str).str.strip().str.title()
    df = df.drop_duplicates()
    df = df.dropna(subset=["transaction_date", "amount_inr"])
    df = df[df["amount_inr"] > 0]
    df = df[df["transaction_type"].isin(["SIP", "Lumpsum", "Redemption"])]
    return df


def main():
    """Read the raw file, clean it and save the result."""
    df = pd.read_csv(RAW_DIR / "1788499980509-304c1255-08_investor_transactions.csv")
    logger.info("Input shape: %s", df.shape)
    result = clean(df)
    if result.empty:
        raise ValueError("Cleaning removed every row; output not written")
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    result.to_csv(PROCESSED_DIR / "clean_transactions.csv", index=False)
    logger.info("Saved clean_transactions.csv: %s", result.shape)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    main()
