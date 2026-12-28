# Scripts
`run_pipeline.py` runs the root-level ETL scripts in order and stops at the first failure. Log: `logs/pipeline.log`.

```bash
python3 scripts/run_pipeline.py --dry-run   # list stages
python3 scripts/run_pipeline.py             # clean, load, export
python3 scripts/run_pipeline.py --inspect   # profile raw files first
python3 scripts/run_pipeline.py --fetch     # download NAV first (overwrites those files)
```
The load replaces table contents, so reruns do not duplicate records.
