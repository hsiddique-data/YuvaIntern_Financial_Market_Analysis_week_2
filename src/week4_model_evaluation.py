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
# MODEL PERFORMANCE EVALUATION
# ============================================================

# ------------------------------------------------------------
# 1. Load the processed dataset
# ------------------------------------------------------------
df = pd.read_csv("data/processed/financial_market_combined.csv")

# ------------------------------------------------------------
# 2. Filter NIFTY 50
# ------------------------------------------------------------
nifty = df[df["Company"] == "NIFTY50"].copy()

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
# 5. Define features and target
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
# 6. Create modeling dataset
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
# 8. Train Linear Regression model
# ------------------------------------------------------------
model = LinearRegression()

model.fit(X_train, y_train)

# ------------------------------------------------------------
# 9. Generate test predictions
# ------------------------------------------------------------
y_pred = model.predict(X_test)

# ------------------------------------------------------------
# 10. Calculate evaluation metrics
# ------------------------------------------------------------
mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

r2 = r2_score(y_test, y_pred)

# ------------------------------------------------------------
# 11. Calculate additional information
# ------------------------------------------------------------
residuals = y_test.values - y_pred

mean_actual = y_test.mean()
mean_absolute_percentage_error = (
    np.mean(np.abs((y_test.values - y_pred) / y_test.values)) * 100
)

# ------------------------------------------------------------
# 12. Display evaluation results
# ------------------------------------------------------------
print("=" * 70)
print("YUVA INTERN - WEEK 4 MODEL PERFORMANCE EVALUATION")
print("=" * 70)

print("\nModel:")
print("Linear Regression")

print("\nTarget:")
print("Next Trading Day NIFTY 50 Closing Price")

print("\nTraining observations:", len(X_train))
print("Testing observations:", len(X_test))

print("\n" + "-" * 70)
print("PERFORMANCE METRICS")
print("-" * 70)

print(f"\nMAE  : {mae:.4f}")
print(f"MSE  : {mse:.4f}")
print(f"RMSE : {rmse:.4f}")
print(f"R²   : {r2:.4f}")

print(f"\nMAPE : {mean_absolute_percentage_error:.4f}%")

print("\n" + "-" * 70)
print("TEST DATA SUMMARY")
print("-" * 70)

print(f"\nActual mean closing price : {mean_actual:.2f}")
print(f"Actual minimum            : {y_test.min():.2f}")
print(f"Actual maximum            : {y_test.max():.2f}")

print(f"\nMean residual             : {residuals.mean():.4f}")
print(f"Minimum residual          : {residuals.min():.4f}")
print(f"Maximum residual          : {residuals.max():.4f}")

# ------------------------------------------------------------
# 13. Save predictions
# ------------------------------------------------------------
results = pd.DataFrame({
    "Date": test_data["Date"].values,
    "Actual_Next_Close": y_test.values,
    "Predicted_Next_Close": y_pred,
    "Residual": residuals
})

results.to_csv(
    "data/processed/week4_predictions.csv",
    index=False
)

print("\nPrediction results saved to:")
print("data/processed/week4_predictions.csv")

print("\nModel evaluation completed successfully.")