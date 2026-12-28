"""Run the ETL pipeline in order and stop at the first failure."""

import argparse
import logging
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGES = [
    "clean_nav.py",
    "clean_transactions.py",
    "clean_performance.py",
    "clean_aum.py",
    "clean_holdings.py",
    "load_database.py",
    "export_dashboard_data.py",
]


def main():
    """Parse options, run each stage and print a summary."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="download NAV files first")
    parser.add_argument("--inspect", action="store_true", help="profile raw CSVs first")
    parser.add_argument("--dry-run", action="store_true", help="list stages only")
    args = parser.parse_args()

    stages = list(STAGES)
    if args.inspect:
        stages.insert(0, "data_ingestion.py")
    if args.fetch:
        stages.insert(0, "live_nav_fetch.py")
    missing = [name for name in stages if not (ROOT / name).is_file()]
    if missing:
        sys.exit(f"Missing scripts: {', '.join(missing)}")
    if args.dry_run:
        print("\n".join(stages))
        return

    log_dir = ROOT / "logs"
    log_dir.mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_dir / "pipeline.log"),
        ],
    )
    for number, name in enumerate(stages, start=1):
        logging.info("[%d/%d] Running %s", number, len(stages), name)
        started = time.perf_counter()
        result = subprocess.run(
            [sys.executable, str(ROOT / name)], cwd=ROOT, capture_output=True, text=True
        )
        output = (result.stdout + result.stderr).strip()
        if output:
            logging.info("%s", output)
        if result.returncode != 0:
            logging.error(
                "%s failed. %d of %d stages completed.", name, number - 1, len(stages)
            )
            sys.exit(result.returncode)
        logging.info("%s done in %.1fs", name, time.perf_counter() - started)
    logging.info("SUCCESS: %d of %d stages completed", len(stages), len(stages))


if __name__ == "__main__":
    main()
