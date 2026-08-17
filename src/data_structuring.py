import os
import pandas as pd

PROCESSED_DATA_DIR = "data/processed"
OUTPUT_FILE = os.path.join(
    PROCESSED_DATA_DIR,
    "financial_market_combined.csv"
)

print("=" * 70)
print("YUVA INTERN - DATA STRUCTURING")
print("=" * 70)

files = [
    file for file in os.listdir(PROCESSED_DATA_DIR)
    if file.endswith("_processed.csv")
]

dataframes = []

for file in sorted(files):

    file_path = os.path.join(PROCESSED_DATA_DIR, file)

    df = pd.read_csv(file_path)

    dataframes.append(df)

    print(
        f"Loaded: {file} | "
        f"Rows: {len(df)} | "
        f"Columns: {len(df.columns)}"
    )

# Combine all instruments
combined_df = pd.concat(
    dataframes,
    ignore_index=True
)

# Ensure chronological ordering
combined_df["Date"] = pd.to_datetime(
    combined_df["Date"]
)

combined_df = combined_df.sort_values(
    ["Date", "Company"]
).reset_index(drop=True)

# Reorder important columns
column_order = [
    "Date",
    "Company",
    "Ticker",
    "Open",
    "High",
    "Low",
    "Close",
    "Adj Close",
    "Volume",
    "Daily_Return",
    "MA_20",
    "MA_50",
    "Rolling_Volatility_20D",
    "Normalized_Price",
    "IQR_Outlier",
    "ZScore_Outlier",
    "Outlier_Status"
]

combined_df = combined_df[column_order]

# Save combined dataset
combined_df.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\n" + "-" * 70)
print("COMBINED DATASET SUMMARY")
print("-" * 70)

print(f"Total rows: {len(combined_df)}")
print(f"Total columns: {len(combined_df.columns)}")
print(f"Companies/instruments: {combined_df['Company'].nunique()}")

print(
    f"Date range: "
    f"{combined_df['Date'].min().date()} "
    f"to "
    f"{combined_df['Date'].max().date()}"
)

print("\nRecords by instrument:")
print(
    combined_df["Company"]
    .value_counts()
    .sort_index()
)

print(f"\nSaved to: {OUTPUT_FILE}")

print("\n" + "=" * 70)
print("DATA STRUCTURING COMPLETED")
print("=" * 70)