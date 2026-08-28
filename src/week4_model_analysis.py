import pandas as pd
import numpy as np

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ============================================================
# YUVA INTERN - WEEK 4
# MODEL PERFORMANCE ANALYSIS
# ============================================================

# ------------------------------------------------------------
# 1. Load original dataset
# ------------------------------------------------------------
df = pd.read_csv("data/processed/financial_market_combined.csv")

nifty = df[df["Company"] == "NIFTY50"].copy()

nifty["Date"] = pd.to_datetime(nifty["Date"])

nifty = nifty.sort_values("Date").reset_index(drop=True)

# ------------------------------------------------------------
# 2. Create next-day target
# ------------------------------------------------------------
nifty["Next_Close"] = nifty["Close"].shift(-1)

# ------------------------------------------------------------
# 3. Load model predictions
# ------------------------------------------------------------
results = pd.read_csv(
    "data/processed/week4_predictions.csv"
)

results["Date"] = pd.to_datetime(results["Date"])

# ------------------------------------------------------------
# 4. Merge today's Close with prediction results
# ------------------------------------------------------------
results = results.merge(
    nifty[["Date", "Close"]],
    on="Date",
    how="left"
)

# ------------------------------------------------------------
# 5. Create naive baseline
# ------------------------------------------------------------
# Baseline prediction:
# tomorrow's Close = today's Close

results["Baseline_Prediction"] = results["Close"]

# ------------------------------------------------------------
# 6. Calculate baseline metrics
# ------------------------------------------------------------
actual = results["Actual_Next_Close"]

baseline = results["Baseline_Prediction"]

baseline_mae = mean_absolute_error(actual, baseline)

baseline_mse = mean_squared_error(actual, baseline)

baseline_rmse = np.sqrt(baseline_mse)

baseline_r2 = r2_score(actual, baseline)

# ------------------------------------------------------------
# 7. Model metrics
# ------------------------------------------------------------
predicted = results["Predicted_Next_Close"]

model_mae = mean_absolute_error(actual, predicted)

model_mse = mean_squared_error(actual, predicted)

model_rmse = np.sqrt(model_mse)

model_r2 = r2_score(actual, predicted)

# ------------------------------------------------------------
# 8. Prediction errors
# ------------------------------------------------------------
percentage_error = (
    np.abs(actual - predicted) / actual * 100
)

within_1_percent = (
    percentage_error <= 1
).mean() * 100

within_2_percent = (
    percentage_error <= 2
).mean() * 100

# ------------------------------------------------------------
# 9. Correlation
# ------------------------------------------------------------
correlation = actual.corr(predicted)

# ------------------------------------------------------------
# 10. Residual statistics
# ------------------------------------------------------------
residuals = actual - predicted

mean_residual = residuals.mean()

median_residual = residuals.median()

std_residual = residuals.std()

# ------------------------------------------------------------
# 11. Largest absolute errors
# ------------------------------------------------------------
results["Absolute_Error"] = np.abs(
    actual - predicted
)

largest_errors = results.nlargest(
    10,
    "Absolute_Error"
)[
    [
        "Date",
        "Actual_Next_Close",
        "Predicted_Next_Close",
        "Absolute_Error"
    ]
]

# ------------------------------------------------------------
# 12. Display results
# ------------------------------------------------------------
print("=" * 75)
print("YUVA INTERN - WEEK 4 MODEL PERFORMANCE ANALYSIS")
print("=" * 75)

print("\nLINEAR REGRESSION")
print("-" * 75)

print(f"MAE  : {model_mae:.4f}")
print(f"MSE  : {model_mse:.4f}")
print(f"RMSE : {model_rmse:.4f}")
print(f"R²   : {model_r2:.4f}")

print("\nBASELINE: TODAY'S CLOSE = TOMORROW'S PREDICTION")
print("-" * 75)

print(f"MAE  : {baseline_mae:.4f}")
print(f"MSE  : {baseline_mse:.4f}")
print(f"RMSE : {baseline_rmse:.4f}")
print(f"R²   : {baseline_r2:.4f}")

print("\nMODEL VS BASELINE")
print("-" * 75)

mae_improvement = (
    (baseline_mae - model_mae)
    / baseline_mae
    * 100
)

rmse_improvement = (
    (baseline_rmse - model_rmse)
    / baseline_rmse
    * 100
)

print(
    f"MAE improvement : {mae_improvement:.2f}%"
)

print(
    f"RMSE improvement: {rmse_improvement:.2f}%"
)

print("\nADDITIONAL ANALYSIS")
print("-" * 75)

print(
    f"Actual vs predicted correlation: "
    f"{correlation:.4f}"
)

print(
    f"Predictions within ±1%: "
    f"{within_1_percent:.2f}%"
)

print(
    f"Predictions within ±2%: "
    f"{within_2_percent:.2f}%"
)

print(
    f"Mean residual: "
    f"{mean_residual:.4f}"
)

print(
    f"Median residual: "
    f"{median_residual:.4f}"
)

print(
    f"Residual standard deviation: "
    f"{std_residual:.4f}"
)

print("\n10 LARGEST ABSOLUTE ERRORS")
print("-" * 75)

print(largest_errors.to_string(index=False))

print("\nAnalysis completed successfully.")