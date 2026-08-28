import pandas as pd

# Load the processed Week 3 dataset
df = pd.read_csv("data/processed/financial_market_combined.csv")

# Filter NIFTY 50
nifty = df[df["Company"] == "NIFTY50"].copy()

# Convert Date to datetime
nifty["Date"] = pd.to_datetime(nifty["Date"])

# Sort chronologically
nifty = nifty.sort_values("Date").reset_index(drop=True)

print("=" * 60)
print("YUVA INTERN - WEEK 4 DATA PREPARATION")
print("=" * 60)

print("\nDataset Shape:")
print(nifty.shape)

print("\nDate Range:")
print("Start:", nifty["Date"].min().date())
print("End:", nifty["Date"].max().date())

print("\nColumn Names:")
print(nifty.columns.tolist())

print("\nData Types:")
print(nifty.dtypes)

print("\nMissing Values:")
print(nifty.isnull().sum())

print("\nDuplicate Rows:")
print(nifty.duplicated().sum())

print("\nFirst 5 Records:")
print(nifty.head())

print("\nLast 5 Records:")
print(nifty.tail())