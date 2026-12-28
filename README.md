# MF Analytics Platform

Comprehensive Mutual Fund Analytics and Performance Monitoring. Individual Data Analyst capstone, Bluestock Fintech.

## Overview and problem
Scheme, NAV, transaction, performance and AUM data sit in separate files. This project cleans and integrates them so funds and investor activity can be compared consistently.

## Objectives
Ingest and clean data, store it in SQLite, analyse it with SQL and notebooks, visualise it in Power BI and suggest funds by risk appetite.

## Features
- Repeatable ETL pipeline with validation and logging
- Five-table SQLite database (78,948 records)
- EDA, performance, VaR/CVaR, cohort, SIP gap and sector concentration analysis
- Power BI dashboard
- Rule-based fund recommender

## Technology
Python, Pandas, NumPy, SciPy, Matplotlib, Seaborn, Plotly, SQL, SQLite, SQLAlchemy, Jupyter, Power BI, Git.

## Architecture
```mermaid
flowchart LR
  A[CSV files] --> B[Cleaning scripts]
  B --> C[(SQLite)]
  C --> D[SQL and notebooks]
  C --> E[CSV export]
  E --> F[Power BI]
  C --> G[Recommender]
```

## Data
40 schemes from 10 AMCs. See [data/README.md](data/README.md).

## Database
| Table | Rows |
|---|---|
| dim_fund | 40 |
| fact_nav | 46,000 |
| fact_transactions | 32,778 |
| fact_performance | 40 |
| fact_aum | 90 |

## ETL workflow
clean NAV, transactions, performance, AUM and holdings, then load the database and export for the dashboard.

## Installation and execution (macOS)
```bash
git clone https://github.com/gourii-hash/MF-Analytics-Platform.git
cd MF-Analytics-Platform
python3 --version          # 3.11 or newer
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 scripts/run_pipeline.py
python3 recommender.py
```
Notebooks: run `jupyter notebook`, then open files in `notebooks/`. `Performance_Analytics.ipynb` is in the root and downloads index data.

## Dashboard preview
![Industry overview](reports/screenshots/dashboard_page1.png)
![Fund performance](reports/screenshots/dashboard_page2.png)

## Project structure
```
data/        raw and processed files
notebooks/   EDA and advanced analytics
scripts/     pipeline runner
sql/         schema and queries
dashboard/   Power BI file and export data
reports/     charts, screenshots, report and slides
*.py         ETL, inspection and recommender scripts
```

## Results
- SBI had the largest latest AUM, ₹12.50 lakh crore (source figure).
- ICICI Pru Midcap had the highest NAV growth, 248.7%.
- 97.8% of investors with 6+ SIPs exceeded a 35-day average gap.
- NAV-derived metrics conflict with the supplied performance data; NAV series appear simulated.

## Future scope
Scheduled ingestion, automated tests, a web interface and portfolio overlap analysis (not yet built).

## Author
Gouri Hiremath

## Disclaimer
Educational project. Not investment advice.
