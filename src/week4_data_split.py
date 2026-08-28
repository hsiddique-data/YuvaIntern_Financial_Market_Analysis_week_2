import pandas as pd

# ============================================================
# YUVA INTERN - WEEK 4
# CHRONOLOGICAL TRAIN-TEST SPLIT
# ============================================================

# Load the processed dataset
df = pd.read_csv("data/processed/financial_market_combined.csv")

# ------------------------------------------------------------
# 1. Filter NIFTY 50
# ------------------------------------------------------------
nifty = df[df["Company"] == "NIFTY50"].copy()

# Convert Date and sort chronologically
nifty["Date"] = pd.to_datetime(nifty["Date"])
nifty = nifty.sort_values("Date").reset_index(drop=True)

# ------------------------------------------------------------
# 2. Create lag features
# ------------------------------------------------------------
nifty["Close_Lag_1"] = nifty["Close"].shift(1)
nifty["Close_Lag_5"] = nifty["Close"].shift(5)
nifty["Close_Lag_10"] = nifty["Close"].shift(10)

# ------------------------------------------------------------
# 3. Create next-day target
# ------------------------------------------------------------
nifty["Next_Close"] = nifty["Close"].shift(-1)

# ------------------------------------------------------------
# 4. Define features and target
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
# 5. Create clean modeling dataset
# ------------------------------------------------------------
model_data = nifty[["Date"] + features + [target]].dropna().reset_index(drop=True)

# ------------------------------------------------------------
# 6. Chronological 80/20 split
# ------------------------------------------------------------
split_index = int(len(model_data) * 0.80)

train_data = model_data.iloc[:split_index].copy()
test_data = model_data.iloc[split_index:].copy()

# ------------------------------------------------------------
# 7. Separate features and target
# ------------------------------------------------------------
X_train = train_data[features]
y_train = train_data[target]

X_test = test_data[features]
y_test = test_data[target]

# ------------------------------------------------------------
# 8. Display split information
# ------------------------------------------------------------
print("=" * 70)
print("YUVA INTERN - WEEK 4 CHRONOLOGICAL DATA SPLIT")
print("=" * 70)

print("\nTotal modeling observations:", len(model_data))
print("Training observations:", len(train_data))
print("Testing observations:", len(test_data))

print("\nTraining percentage:",
      round(len(train_data) / len(model_data) * 100, 2), "%")

print("Testing percentage:",
      round(len(test_data) / len(model_data) * 100, 2), "%")

print("\nTraining date range:")
print("Start:", train_data["Date"].min().date())
print("End:", train_data["Date"].max().date())

print("\nTesting date range:")
print("Start:", test_data["Date"].min().date())
print("End:", test_data["Date"].max().date())

print("\nX_train shape:", X_train.shape)
print("y_train shape:", y_train.shape)

print("X_test shape:", X_test.shape)
print("y_test shape:", y_test.shape)

print("\nData shuffled: NO")
print("Split method: Chronological 80/20")