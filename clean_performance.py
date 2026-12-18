import pandas as pd
import os


df = pd.read_csv(
    "data/raw/1788499985420-bb134abf-07_scheme_performance.csv"
)

print("Original Shape:", df.shape)


text_columns = [
    'scheme_name',
    'fund_house',
    'category',
    'plan',
    'risk_grade'
]

for col in text_columns:
    df[col] = df[col].astype(str).str.strip()

numeric_columns = [
    'return_1yr_pct',
    'return_3yr_pct',
    'return_5yr_pct',
    'benchmark_3yr_pct',
    'alpha',
    'beta',
    'sharpe_ratio',
    'sortino_ratio',
    'std_dev_ann_pct',
    'max_drawdown_pct',
    'aum_crore',
    'expense_ratio_pct',
    'morningstar_rating'
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors='coerce')


df = df.drop_duplicates(subset=['amfi_code'])


print("\nMissing Values:")
print(df.isnull().sum())


print("\nExpense Ratio Outside 0.1%-2.5%:")
print(
    df[
        (df['expense_ratio_pct'] < 0.1) |
        (df['expense_ratio_pct'] > 2.5)
    ][['scheme_name', 'expense_ratio_pct']]
)


print("\nNegative Sharpe Ratios:")
print(df[df['sharpe_ratio'] < 0][
    ['scheme_name', 'sharpe_ratio']
])


print("\nInvalid Morningstar Ratings:")
print(df[
    ~df['morningstar_rating'].between(1, 5)
][['scheme_name', 'morningstar_rating']])


print("\nInvalid AUM:")
print(df[df['aum_crore'] < 0].shape[0])


os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/clean_performance.csv",
    index=False
)

print("\nCleaning Completed!")
print("Final Shape:", df.shape)

print("\nCleaned Data Preview:")
print(df.head())

print("\nSaved: data/processed/clean_performance.csv")