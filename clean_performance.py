"""Clean scheme performance data and report range anomalies."""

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
    for col in ["scheme_name", "fund_house", "category", "plan", "risk_grade"]:
        df[col] = df[col].astype(str).str.strip()
    numeric_columns = [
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
    ]
    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.drop_duplicates(subset=["amfi_code"])
    checks = {
        "expense ratio outside 0.1-2.5%": ~df["expense_ratio_pct"].between(0.1, 2.5),
        "negative Sharpe ratio": df["sharpe_ratio"] < 0,
        "invalid Morningstar rating": ~df["morningstar_rating"].between(1, 5),
        "negative AUM": df["aum_crore"] < 0,
    }
    for label, mask in checks.items():
        if mask.any():
            logger.warning("%s: %d row(s)", label, mask.sum())
    return df


def main():
    """Read the raw file, clean it and save the result."""
    df = pd.read_csv(RAW_DIR / "1788499985420-bb134abf-07_scheme_performance.csv")
    logger.info("Input shape: %s", df.shape)
    result = clean(df)
    if result.empty:
        raise ValueError("Cleaning removed every row; output not written")
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    result.to_csv(PROCESSED_DIR / "clean_performance.csv", index=False)
    logger.info("Saved clean_performance.csv: %s", result.shape)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    main()
