"""Suggest three funds by risk appetite, ranked by source Sharpe ratio.

Educational tool only; not financial advice.
"""

import logging
import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
DB_PATH = BASE_DIR / "mf_analytics.db"
VALID_RISKS = ("Low", "Moderate", "High")
QUERY = """
SELECT d.amfi_code, d.scheme_name, d.fund_house, d.category, d.risk_grade,
       p.sharpe_ratio, p.std_dev_ann_pct, p.max_drawdown_pct, p.expense_ratio_pct
FROM dim_fund d
INNER JOIN fact_performance p ON d.amfi_code = p.amfi_code
WHERE LOWER(d.risk_grade) = LOWER(?) AND p.sharpe_ratio IS NOT NULL
ORDER BY p.sharpe_ratio DESC
LIMIT 3
"""

logger = logging.getLogger(__name__)


def recommend_funds(risk_appetite):
    """Return up to three funds for Low, Moderate or High risk appetite."""
    risk = risk_appetite.strip().capitalize()
    if risk not in VALID_RISKS:
        raise ValueError("Risk appetite must be Low, Moderate, or High")
    if not DB_PATH.is_file():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")
    with closing(
        sqlite3.connect(f"{DB_PATH.as_uri()}?mode=ro", uri=True)
    ) as connection:
        return pd.read_sql_query(QUERY, connection, params=(risk,))


def main():
    """Prompt for a risk appetite and print the recommendations."""
    print("MUTUAL FUND RECOMMENDATION SYSTEM")
    try:
        result = recommend_funds(input("Enter risk appetite (Low/Moderate/High): "))
    except (ValueError, FileNotFoundError) as error:
        raise SystemExit(f"Error: {error}") from error
    if result.empty:
        print("No matching funds found.")
    else:
        print("\nTOP 3 RECOMMENDED FUNDS\n")
        print(result.to_string(index=False))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    main()
