import pandas as pd
import os
import glob

DATA_PATH = "data/raw"

csv_files = glob.glob(os.path.join(DATA_PATH , "*.csv"))

print(f"Total CSV files found : {len(csv_files)}") 


for file in csv_files :
    df = pd.read_csv(file)
    filename = os.path.basename(file)

    print("\n" + "=" * 60)
    print(f"DATASET: {filename}")
    print("=" * 60)

    print("\nShape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst Five Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nPotential Data Anomalies:")
    
    numeric_cols = df.select_dtypes(include="number").columns
    print("\nNegative Values:")

    for col in numeric_cols:
        count = (df[col] == 0).sum()
        if count > 0:
             print(f"{col}: {count}")
    
    print("\nPotential Outliers:")
    for col in numeric_cols:
         Q1 = df[col].quantile(0.25)
         Q3 = df[col].quantile(0.75)
         IQR = Q3 - Q1

         lower = Q1 - 1.5 *IQR
         upper = Q3 + 1.5 * IQR

         outliers = df[
              (df[col] < lower) |
              (df[col] > upper)
         ]
         if len(outliers) > 0:
              print(f"{col}: {len(outliers)} potential outliers")
    

    print("\nDate Anomalies:")

    for col in df.columns:

        if "date" in col.lower():

            dates = pd.to_datetime(df[col], errors="coerce")

            invalid_dates = pd.isna(dates).sum()
            future_dates = (dates > pd.Timestamp.now()).sum()
            
            print(f"{col}:")
            print(f"Invalid dates: {invalid_dates}")
            print(f"Future dates: {future_dates}")

print("\n" + "=" * 60)
print("DATA INGESTION AND INSPECTION COMPLETED")
print("=" * 60)




