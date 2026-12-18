import pandas as pd

df = pd.read_csv(
    "data/raw/1788499984134-b0cbf625-03_aum_by_fund_house.csv"
)

print("Original Shape:", df.shape)


df["date"] = pd.to_datetime(df["date"], errors="coerce")


numeric_columns = [
    "aum_lakh_crore",
    "aum_crore",
    "num_schemes"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")


df = df.drop_duplicates()


df = df.dropna()
df = df[
    (df["aum_crore"] > 0) &
    (df["num_schemes"] > 0)
]


df = df.sort_values(["date", "fund_house"])

print("\nCleaning Completed!")
print("Final Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())


df.to_csv("data/processed/clean_aum.csv", index=False)

print("\nSaved: data/processed/clean_aum.csv")