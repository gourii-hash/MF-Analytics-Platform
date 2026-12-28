"""Download NAV history for six schemes from api.mfapi.in."""

import logging
from pathlib import Path

import pandas as pd
import requests

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
SCHEMES = {
    "HDFC_Top_100": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841",
}

logger = logging.getLogger(__name__)


def main():
    """Fetch each scheme; exit with an error if any request fails."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    failed = []
    for name, code in SCHEMES.items():
        try:
            response = requests.get(f"https://api.mfapi.in/mf/{code}", timeout=30)
            response.raise_for_status()
            df = pd.DataFrame(response.json()["data"])
            if df.empty:
                raise ValueError("empty response")
            df["scheme_code"] = code
            df["scheme_name"] = name
            df.to_csv(RAW_DIR / f"{name}_NAV.csv", index=False)
            logger.info("Downloaded %s: %d records", name, len(df))
        except (requests.RequestException, KeyError, ValueError) as error:
            logger.error("Failed %s: %s", name, error)
            failed.append(name)
    if failed:
        raise SystemExit(f"Failed downloads: {', '.join(failed)}")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    main()
