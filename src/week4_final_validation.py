import os
import pandas as pd
import numpy as np

from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ============================================================
# YUVA INTERN - WEEK 4
# FINAL PROJECT VALIDATION
# ============================================================

print("=" * 75)
print("YUVA INTERN - WEEK 4 FINAL PROJECT VALIDATION")
print("=" * 75)

# ------------------------------------------------------------
# 1. Required files
# ------------------------------------------------------------

required_files = [
    "data/processed/financial_market_combined.csv",
    "data/processed/week4_predictions.csv",

    "visualizations/week4/actual_vs_predicted.png",
    "visualizations/week4/residuals_over_time.png",
    "visualizations/week4/residual_distribution.png",
    "visualizations/week4/actual_vs_predicted_scatter.png"
]

print("\nFILE VALIDATION")
print("-" * 75)

all_files_exist = True

for file in required_files:

    exists = os.path.exists(file)

    status = "PASS" if exists else "FAIL"

    print(f"{status}: {file}")

    if not exists:
        all_files_exist = False


# ------------------------------------------------------------
# 2. Load dataset
# ------------------------------------------------------------

df = pd.read_csv(
    "data/processed/financial_market_combined.csv"
)

nifty = df[
    df["Company"] == "NIFTY50"
].copy()

nifty["Date"] = pd.to_datetime(
    nifty["Date"]
)

nifty = nifty.sort_values(
    "Date"
).reset_index(drop=True)


# ------------------------------------------------------------
# 3. Create modeling dataset
# ------------------------------------------------------------

nifty["Close_Lag_1"] = nifty["Close"].shift(1)
nifty["Close_Lag_5"] = nifty["Close"].shift(5)
nifty["Close_Lag_10"] = nifty["Close"].shift(10)

nifty["Next_Close"] = nifty["Close"].shift(-1)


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


model_data = nifty[
    ["Date"] + features + [target]
].dropna().reset_index(drop=True)


# ------------------------------------------------------------
# 4. Validate dataset
# ------------------------------------------------------------

print("\nDATASET VALIDATION")
print("-" * 75)

print("NIFTY 50 observations:", len(nifty))

print("Modeling observations:", len(model_data))

print(
    "Modeling columns:",
    len(model_data.columns)
)

print(
    "Missing values:",
    model_data.isnull().sum().sum()
)

print(
    "Duplicate rows:",
    model_data.duplicated().sum()
)

print(
    "Start date:",
    model_data["Date"].min().date()
)

print(
    "End date:",
    model_data["Date"].max().date()
)


# ------------------------------------------------------------
# 5. Chronological split
# ------------------------------------------------------------

split_index = int(
    len(model_data) * 0.80
)

train_data = model_data.iloc[
    :split_index
].copy()

test_data = model_data.iloc[
    split_index:
].copy()


X_train = train_data[features]
y_train = train_data[target]

X_test = test_data[features]
y_test = test_data[target]


print("\nTRAIN-TEST VALIDATION")
print("-" * 75)

print(
    "Training observations:",
    len(train_data)
)

print(
    "Testing observations:",
    len(test_data)
)

print(
    "Training percentage:",
    round(len(train_data) / len(model_data) * 100, 2),
    "%"
)

print(
    "Testing percentage:",
    round(len(test_data) / len(model_data) * 100, 2),
    "%"
)

print(
    "Training period:",
    train_data["Date"].min().date(),
    "to",
    train_data["Date"].max().date()
)

print(
    "Testing period:",
    test_data["Date"].min().date(),
    "to",
    test_data["Date"].max().date()
)

print("Data shuffled: NO")


# ------------------------------------------------------------
# 6. Train final Linear Regression
# ------------------------------------------------------------

model = LinearRegression()

model.fit(
    X_train,
    y_train
)

y_pred = model.predict(
    X_test
)


# ------------------------------------------------------------
# 7. Calculate final metrics
# ------------------------------------------------------------

mae = mean_absolute_error(
    y_test,
    y_pred
)

mse = mean_squared_error(
    y_test,
    y_pred
)

rmse = np.sqrt(mse)

r2 = r2_score(
    y_test,
    y_pred
)

mape = (
    np.mean(
        np.abs(
            (y_test.values - y_pred)
            / y_test.values
        )
    )
    * 100
)


# ------------------------------------------------------------
# 8. Validate prediction file
# ------------------------------------------------------------

prediction_file = pd.read_csv(
    "data/processed/week4_predictions.csv"
)

prediction_file["Date"] = pd.to_datetime(
    prediction_file["Date"]
)


print("\nMODEL VALIDATION")
print("-" * 75)

print("Model: Linear Regression")

print("Number of features:", len(features))

print("Target:", target)

print(f"MAE : {mae:.4f}")
print(f"MSE : {mse:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"R²  : {r2:.4f}")
print(f"MAPE: {mape:.4f}%")


# ------------------------------------------------------------
# 9. Prediction-file validation
# ------------------------------------------------------------

print("\nPREDICTION FILE VALIDATION")
print("-" * 75)

print(
    "Prediction rows:",
    len(prediction_file)
)

print(
    "Expected test rows:",
    len(test_data)
)

print(
    "Prediction missing values:",
    prediction_file.isnull().sum().sum()
)


# ------------------------------------------------------------
# 10. Final status
# ------------------------------------------------------------

print("\n" + "=" * 75)

if all_files_exist:
    print("FINAL STATUS: PASS")
    print("All required Week 4 files are available.")
else:
    print("FINAL STATUS: CHECK REQUIRED FILES")

print("=" * 75)

print("\nWeek 4 technical validation completed.")