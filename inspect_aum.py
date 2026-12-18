import pandas as pd

df = pd.read_csv(
    "data/raw/1788499984134-b0cbf625-03_aum_by_fund_house.csv"
)

print("Shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nFirst 5 Rows:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())
