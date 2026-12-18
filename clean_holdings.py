import pandas as pd
import os

file_path = "data/raw/1788499982117-e3d6ab98-09_portfolio_holdings.csv"

df = pd.read_csv(file_path)

print("Original Shape:", df.shape)

# Convert portfolio date
df['portfolio_date'] = pd.to_datetime(
    df['portfolio_date'],
    errors='coerce'
)

# Remove duplicates
df = df.drop_duplicates()

# Convert numeric columns
numeric_cols = [
    'weight_pct',
    'market_value_cr',
    'current_price_inr'
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Remove invalid records
df = df.dropna()

df = df[
    (df['weight_pct'] > 0) &
    (df['market_value_cr'] > 0) &
    (df['current_price_inr'] > 0)
]

# Clean text columns
text_cols = ['stock_symbol', 'stock_name', 'sector']

for col in text_cols:
    df[col] = df[col].astype(str).str.strip()

# Check portfolio weights
print("\nPortfolio Weight Validation:")
print(df.groupby('amfi_code')['weight_pct'].sum())

# Final checks
print("\nMissing Values:")
print(df.isnull().sum())

print("\nFinal Shape:", df.shape)

# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/clean_holdings.csv",
    index=False
)

print("\nSaved: data/processed/clean_holdings.csv")
