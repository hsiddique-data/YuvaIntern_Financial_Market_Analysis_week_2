import os
import pandas as pd
import numpy as np

RAW_DATA_DIR = "data/raw"
PROCESSED_DATA_DIR = "data/processed"

os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)

print("=" * 70)
print("YUVA INTERN - DATA CLEANING AND VALIDATION")
print("=" * 70)

files = [
    file for file in os.listdir(RAW_DATA_DIR)
    if file.endswith(".csv")
]

for file in sorted(files):

    print("\n" + "-" * 70)
    print(f"PROCESSING: {file}")
    print("-" * 70)

    input_path = os.path.join(RAW_DATA_DIR, file)
    df = pd.read_csv(input_path)

    original_rows = len(df)

    # -----------------------------------------------------
    # 1. Convert Date to datetime
    # -----------------------------------------------------

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # -----------------------------------------------------
    # 2. Remove rows with invalid dates
    # -----------------------------------------------------

    invalid_dates = df["Date"].isna().sum()

    if invalid_dates > 0:
        print(f"Invalid dates found: {invalid_dates}")
        df = df.dropna(subset=["Date"])

    # -----------------------------------------------------
    # 3. Remove duplicate rows
    # -----------------------------------------------------

    duplicates = df.duplicated().sum()

    if duplicates > 0:
        print(f"Duplicate rows removed: {duplicates}")
        df = df.drop_duplicates()

    # -----------------------------------------------------
    # 4. Sort data chronologically
    # -----------------------------------------------------

    df = df.sort_values("Date").reset_index(drop=True)

    # -----------------------------------------------------
    # 5. Check financial consistency
    # -----------------------------------------------------

    invalid_high_low = (df["High"] < df["Low"]).sum()

    invalid_high_open = (df["High"] < df["Open"]).sum()

    invalid_high_close = (df["High"] < df["Close"]).sum()

    invalid_low_open = (df["Low"] > df["Open"]).sum()

    invalid_low_close = (df["Low"] > df["Close"]).sum()

    invalid_volume = (df["Volume"] < 0).sum()

    print(f"High < Low violations: {invalid_high_low}")
    print(f"High < Open violations: {invalid_high_open}")
    print(f"High < Close violations: {invalid_high_close}")
    print(f"Low > Open violations: {invalid_low_open}")
    print(f"Low > Close violations: {invalid_low_close}")
    print(f"Negative volume records: {invalid_volume}")

    # -----------------------------------------------------
    # 6. Missing-value check after cleaning
    # -----------------------------------------------------

    missing_values = df.isnull().sum().sum()

    print(f"Missing values after cleaning: {missing_values}")

    # -----------------------------------------------------
    # 7. Create daily return
    # -----------------------------------------------------

    df["Daily_Return"] = df["Adj Close"].pct_change()

    # -----------------------------------------------------
    # 8. Create 20-day moving average
    # -----------------------------------------------------

    df["MA_20"] = df["Adj Close"].rolling(window=20).mean()

    # -----------------------------------------------------
    # 9. Create 50-day moving average
    # -----------------------------------------------------

    df["MA_50"] = df["Adj Close"].rolling(window=50).mean()

    # -----------------------------------------------------
    # 10. Rolling volatility
    # -----------------------------------------------------

    df["Rolling_Volatility_20D"] = (
        df["Daily_Return"]
        .rolling(window=20)
        .std()
    )

    # -----------------------------------------------------
    # 11. Normalized price
    # Base value = 100
    # -----------------------------------------------------

    first_valid_price = df["Adj Close"].iloc[0]

    if first_valid_price != 0:
        df["Normalized_Price"] = (
            df["Adj Close"] / first_valid_price
        ) * 100
    else:
        df["Normalized_Price"] = np.nan

    # -----------------------------------------------------
    # 12. Save processed dataset
    # -----------------------------------------------------

    output_path = os.path.join(
        PROCESSED_DATA_DIR,
        file.replace("_raw.csv", "_processed.csv")
    )

    df.to_csv(output_path, index=False)

    print(f"Original rows: {original_rows}")
    print(f"Final rows: {len(df)}")
    print(f"Final columns: {len(df.columns)}")
    print(f"Saved: {output_path}")

print("\n" + "=" * 70)
print("DATA CLEANING AND PROCESSING COMPLETED")
print("=" * 70)