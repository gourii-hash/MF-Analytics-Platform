import pandas as pd
import os

df = pd.read_csv("data/raw/1788499983331-4389156d-02_nav_history.csv")

print("Original Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

df['date'] = pd.to_datetime(
    df['date'],
    errors='coerce'
)

df['nav'] = pd.to_numeric(
    df['nav'],
    errors='coerce'
)

df = df.sort_values(
    by=['amfi_code', 'date']
)

df = df.drop_duplicates(
    subset=['amfi_code', 'date']
)

df['nav'] = df.groupby('amfi_code')['nav'].ffill()

df = df[df['nav'] > 0]
df['daily_return'] = (
    df.groupby('amfi_code')['nav'].pct_change()
)

os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/clean_nav.csv",
    index=False
)

print("\nCleaning completed!")
print("Final Shape:", df.shape)
print(df.head())
