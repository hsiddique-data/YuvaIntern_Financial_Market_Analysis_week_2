import os
import pandas as pd

RAW_DATA_DIR = "data/raw"

print("=" * 70)
print("YUVA INTERN - INITIAL DATA ASSESSMENT")
print("=" * 70)

files = [
    file for file in os.listdir(RAW_DATA_DIR)
    if file.endswith(".csv")
]

print(f"\nNumber of raw files found: {len(files)}")

for file in sorted(files):

    file_path = os.path.join(RAW_DATA_DIR, file)

    print("\n" + "-" * 70)
    print(f"FILE: {file}")
    print("-" * 70)

    df = pd.read_csv(file_path)

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:")
    print(df.duplicated().sum())

    print("\nFirst 5 records:")
    print(df.head())

    print("\nLast 5 records:")
    print(df.tail())

print("\n" + "=" * 70)
print("INITIAL DATA ASSESSMENT COMPLETED")
print("=" * 70)