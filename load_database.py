import pandas as pd
from sqlalchemy import create_engine, event
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

DB_PATH = BASE_DIR / "mf_analytics.db"

# Database connection
engine = create_engine(f"sqlite:///{DB_PATH}")

@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


print("\n" + "=" * 60)
print("MF ANALYTICS PLATFORM - ETL PIPELINE")
print("=" * 60)


# 1. Read datasets
fund = pd.read_csv(
    RAW_DIR / "1788499983024-b042c300-01_fund_master.csv"
)

nav = pd.read_csv(PROCESSED_DIR / "clean_nav.csv")

transactions = pd.read_csv(
    PROCESSED_DIR / "clean_transactions.csv"
)

performance = pd.read_csv(
    PROCESSED_DIR / "clean_performance.csv"
)

aum = pd.read_csv(PROCESSED_DIR / "clean_aum.csv")


# 2. Prepare dimension table
dim_fund = fund[
    [
        "amfi_code",
        "scheme_name",
        "fund_house",
        "category",
        "plan",
        "risk_category"
    ]
].rename(columns={
    "risk_category": "risk_grade"
})


# 3. Prepare NAV table
fact_nav = nav[
    [
        "amfi_code",
        "date",
        "nav",
        "daily_return"
    ]
]


# 4. Prepare transactions table
fact_transactions = transactions[
    [
        "investor_id",
        "transaction_date",
        "amfi_code",
        "transaction_type",
        "amount_inr",
        "state",
        "city",
        "city_tier",
        "age_group",
        "gender",
        "annual_income_lakh",
        "payment_mode",
        "kyc_status"
    ]
]


# 5. Prepare performance table
fact_performance = performance[
    [
        "amfi_code",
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
        "morningstar_rating"
    ]
]


# 6. Prepare AUM table
fact_aum = aum[
    [
        "date",
        "fund_house",
        "aum_lakh_crore",
        "aum_crore",
        "num_schemes"
    ]
]


# 7. Validate data
print("\nChecking data...")

assert dim_fund["amfi_code"].notna().all()
assert dim_fund["amfi_code"].is_unique

fund_codes = set(dim_fund["amfi_code"])

for name, df in [
    ("NAV", fact_nav),
    ("Transactions", fact_transactions),
    ("Performance", fact_performance)
]:
    missing_codes = set(df["amfi_code"].dropna()) - fund_codes

    if missing_codes:
        raise ValueError(
            f"{name} contains AMFI codes missing from fund master: "
            f"{list(missing_codes)[:10]}"
        )

print("Data validation successful!")


# 8. Load data into database
tables = {
    "dim_fund": dim_fund,
    "fact_nav": fact_nav,
    "fact_transactions": fact_transactions,
    "fact_performance": fact_performance,
    "fact_aum": fact_aum
}


# Delete old data and reload to avoid duplicates
with engine.begin() as connection:

    connection.exec_driver_sql("DELETE FROM fact_nav")
    connection.exec_driver_sql("DELETE FROM fact_transactions")
    connection.exec_driver_sql("DELETE FROM fact_performance")
    connection.exec_driver_sql("DELETE FROM fact_aum")
    connection.exec_driver_sql("DELETE FROM dim_fund")

    for table_name, df in tables.items():

        df.to_sql(
            table_name,
            connection,
            if_exists="append",
            index=False
        )

        print(
            f"Loaded {len(df):,} records into {table_name}"
        )


# 9. Verify database
print("\n" + "=" * 60)
print("DATABASE VERIFICATION")
print("=" * 60)

with engine.connect() as connection:

    for table_name in tables:

        result = connection.exec_driver_sql(
            f"SELECT COUNT(*) FROM {table_name}"
        )

        count = result.scalar()

        print(f"{table_name}: {count:,} records")


print("\nETL PIPELINE COMPLETED SUCCESSFULLY!")

engine.dispose()