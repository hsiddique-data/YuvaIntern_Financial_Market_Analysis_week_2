import pandas as pd

# ============================================================
# YUVA INTERN - WEEK 4
# FEATURE ENGINEERING & TARGET CREATION
# ============================================================

# Load the processed Week 3 dataset
df = pd.read_csv("data/processed/financial_market_combined.csv")

# ------------------------------------------------------------
# 1. Filter NIFTY 50
# ------------------------------------------------------------
nifty = df[df["Company"] == "NIFTY50"].copy()

# Convert Date to datetime
nifty["Date"] = pd.to_datetime(nifty["Date"])

# Sort chronologically
nifty = nifty.sort_values("Date").reset_index(drop=True)

# ------------------------------------------------------------
# 2. Create lag features
# ------------------------------------------------------------
nifty["Close_Lag_1"] = nifty["Close"].shift(1)
nifty["Close_Lag_5"] = nifty["Close"].shift(5)
nifty["Close_Lag_10"] = nifty["Close"].shift(10)

# ------------------------------------------------------------
# 3. Create target variable
# ------------------------------------------------------------
# Predict the next trading day's closing price
nifty["Next_Close"] = nifty["Close"].shift(-1)

# ------------------------------------------------------------
# 4. Define model features
# ------------------------------------------------------------
features = [
    "Open",
    "High",
    "Low",
    "Volume",
    "Daily_Return",
    "MA_20",
    "MA_50",
    "Rolling_Volatility_20D",
    "Close_Lag_1",
    "Close_Lag_5",
    "Close_Lag_10"
]

target = "Next_Close"

# ------------------------------------------------------------
# 5. Create modeling dataset
# ------------------------------------------------------------
model_data = nifty[["Date"] + features + [target]].copy()

# Remove rows with missing values created by rolling/lag features
model_data = model_data.dropna().reset_index(drop=True)

# ------------------------------------------------------------
# 6. Display results
# ------------------------------------------------------------
print("=" * 70)
print("YUVA INTERN - WEEK 4 FEATURE ENGINEERING")
print("=" * 70)

print("\nOriginal NIFTY50 observations:", len(nifty))
print("Modeling observations:", len(model_data))

print("\nFeatures used:")
for feature in features:
    print("-", feature)

print("\nTarget variable:")
print("-", target)

print("\nModeling dataset shape:")
print(model_data.shape)

print("\nMissing values after preprocessing:")
print(model_data.isnull().sum())

print("\nFirst 5 modeling records:")
print(model_data.head())

print("\nLast 5 modeling records:")
print(model_data.tail())

print("\nDate range used:")
print("Start:", model_data["Date"].min().date())
print("End:", model_data["Date"].max().date())