import pandas as pd
import os


df = pd.read_csv(
    "data/raw/1788499980509-304c1255-08_investor_transactions.csv"
)

print("Original Shape:", df.shape)


df['transaction_date'] = pd.to_datetime(
    df['transaction_date'],
    errors='coerce'
)


df['amount_inr'] = pd.to_numeric(
    df['amount_inr'],
    errors='coerce'
)


df['transaction_type'] = (
    df['transaction_type']
    .astype(str)
    .str.strip()
    .str.upper()
)

df['transaction_type'] = df['transaction_type'].replace({
    'LUMPSUM': 'Lumpsum',
    'REDEMPTION': 'Redemption'

})


df['kyc_status'] = (
    df['kyc_status'].astype(str).str.strip().str.title()
)


df = df.drop_duplicates()


valid_types = ['SIP', 'Lumpsum', 'Redemption']

invalid_types = df[
    ~df['transaction_type'].isin(valid_types)
]

print("\nInvalid Transaction Types:")
print(invalid_types['transaction_type'].unique())


print("\nInvalid Amounts:")
print(df[df['amount_inr'] <= 0].shape[0])


print("\nInvalid Dates:")
print(df['transaction_date'].isna().sum())
df = df.dropna(subset=['transaction_date', 'amount_inr'])

df = df[df['amount_inr'] > 0]
df = df[df['transaction_type'].isin(valid_types)]
print("\nAfter Removing Invalid Records:")
print("Shape:", df.shape)


print("\nKYC Status Distribution:")
print(df['kyc_status'].value_counts())


os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/clean_transactions.csv",
    index=False
)

print("\nCleaning Completed!")
print("Final Shape:", df.shape)

print("\nCleaned Data Preview:")
print(df.head())

print("\nSaved: data/processed/clean_transactions.csv")