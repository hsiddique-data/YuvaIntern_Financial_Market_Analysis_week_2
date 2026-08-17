import pandas as pd

FILE_PATH = "data/processed/financial_market_combined.csv"

print("=" * 70)
print("YUVA INTERN - FINAL DATA QUALITY VALIDATION")
print("=" * 70)

df = pd.read_csv(FILE_PATH)

# ---------------------------------------------------------
# Basic information
# ---------------------------------------------------------

print("\nDATASET INFORMATION")
print("-" * 70)

print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

print(f"Unique instruments: {df['Company'].nunique()}")
print(f"Unique tickers: {df['Ticker'].nunique()}")

# ---------------------------------------------------------
# Date validation
# ---------------------------------------------------------

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

print("\nDATE VALIDATION")
print("-" * 70)

print(f"Invalid dates: {df['Date'].isna().sum()}")
print(f"Minimum date: {df['Date'].min().date()}")
print(f"Maximum date: {df['Date'].max().date()}")

# ---------------------------------------------------------
# Missing values
# ---------------------------------------------------------

print("\nMISSING VALUE CHECK")
print("-" * 70)

missing = df.isnull().sum()

print(missing)

print(
    f"\nTotal missing values: "
    f"{missing.sum()}"
)

# ---------------------------------------------------------
# Duplicate check
# ---------------------------------------------------------

print("\nDUPLICATE CHECK")
print("-" * 70)

print(
    f"Duplicate rows: "
    f"{df.duplicated().sum()}"
)

print(
    f"Duplicate Date + Company records: "
    f"{df.duplicated(['Date', 'Company']).sum()}"
)

# ---------------------------------------------------------
# Numeric validation
# ---------------------------------------------------------

numeric_columns = [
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
    "Normalized_Price"
]

print("\nNUMERIC COLUMN VALIDATION")
print("-" * 70)

for column in numeric_columns:

    invalid_numeric = pd.to_numeric(
        df[column],
        errors="coerce"
    ).isna().sum()

    print(
        f"{column}: "
        f"{invalid_numeric} invalid values"
    )

# ---------------------------------------------------------
# Financial consistency
# ---------------------------------------------------------

print("\nFINANCIAL CONSISTENCY CHECK")
print("-" * 70)

checks = {
    "High < Low": (df["High"] < df["Low"]).sum(),
    "High < Open": (df["High"] < df["Open"]).sum(),
    "High < Close": (df["High"] < df["Close"]).sum(),
    "Low > Open": (df["Low"] > df["Open"]).sum(),
    "Low > Close": (df["Low"] > df["Close"]).sum(),
    "Negative Volume": (df["Volume"] < 0).sum(),
    "Non-positive Close": (df["Close"] <= 0).sum()
}

for check, count in checks.items():
    print(f"{check}: {count}")

# ---------------------------------------------------------
# Outlier summary
# ---------------------------------------------------------

print("\nOUTLIER FLAG SUMMARY")
print("-" * 70)

print(
    df["Outlier_Status"]
    .value_counts()
)

# ---------------------------------------------------------
# Company record counts
# ---------------------------------------------------------

print("\nRECORD COUNT BY INSTRUMENT")
print("-" * 70)

print(
    df["Company"]
    .value_counts()
    .sort_index()
)

# ---------------------------------------------------------
# Final status
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("FINAL DATA QUALITY VALIDATION COMPLETED")
print("=" * 70)