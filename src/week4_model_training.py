import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

# ============================================================
# YUVA INTERN - WEEK 4
# LINEAR REGRESSION MODEL TRAINING
# ============================================================

# ------------------------------------------------------------
# 1. Load the processed dataset
# ------------------------------------------------------------
df = pd.read_csv("data/processed/financial_market_combined.csv")

# ------------------------------------------------------------
# 2. Filter NIFTY 50
# ------------------------------------------------------------
nifty = df[df["Company"] == "NIFTY50"].copy()

# Convert Date to datetime and sort chronologically
nifty["Date"] = pd.to_datetime(nifty["Date"])
nifty = nifty.sort_values("Date").reset_index(drop=True)

# ------------------------------------------------------------
# 3. Create lag features
# ------------------------------------------------------------
nifty["Close_Lag_1"] = nifty["Close"].shift(1)
nifty["Close_Lag_5"] = nifty["Close"].shift(5)
nifty["Close_Lag_10"] = nifty["Close"].shift(10)

# ------------------------------------------------------------
# 4. Create next-day target
# ------------------------------------------------------------
nifty["Next_Close"] = nifty["Close"].shift(-1)

# ------------------------------------------------------------
# 5. Define model features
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
# 6. Create clean modeling dataset
# ------------------------------------------------------------
model_data = nifty[["Date"] + features + [target]].dropna().reset_index(drop=True)

# ------------------------------------------------------------
# 7. Chronological 80/20 split
# ------------------------------------------------------------
split_index = int(len(model_data) * 0.80)

train_data = model_data.iloc[:split_index].copy()
test_data = model_data.iloc[split_index:].copy()

X_train = train_data[features]
y_train = train_data[target]

X_test = test_data[features]
y_test = test_data[target]

# ------------------------------------------------------------
# 8. Create and train Linear Regression model
# ------------------------------------------------------------
model = LinearRegression()

model.fit(X_train, y_train)

# ------------------------------------------------------------
# 9. Generate predictions
# ------------------------------------------------------------
y_pred_train = model.predict(X_train)
y_pred_test = model.predict(X_test)

# ------------------------------------------------------------
# 10. Display model information
# ------------------------------------------------------------
print("=" * 70)
print("YUVA INTERN - WEEK 4 LINEAR REGRESSION MODEL")
print("=" * 70)

print("\nModel:")
print("Linear Regression")

print("\nTraining observations:", len(X_train))
print("Testing observations:", len(X_test))

print("\nNumber of features:", len(features))

print("\nFeatures:")
for feature in features:
    print("-", feature)

print("\nTarget:")
print(target)

print("\nModel Intercept:")
print(model.intercept_)

print("\nModel Coefficients:")
for feature, coefficient in zip(features, model.coef_):
    print(f"{feature}: {coefficient}")

print("\nPrediction Summary:")
print("First 5 actual values:")
print(y_test.head().values)

print("\nFirst 5 predicted values:")
print(y_pred_test[:5])

print("\nModel training completed successfully.")