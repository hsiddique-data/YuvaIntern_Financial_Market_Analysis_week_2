import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ============================================================
# YUVA INTERN - WEEK 4
# MODEL VISUALIZATIONS
# ============================================================

# ------------------------------------------------------------
# 1. Load prediction results
# ------------------------------------------------------------
results = pd.read_csv("data/processed/week4_predictions.csv")

results["Date"] = pd.to_datetime(results["Date"])

# Calculate residuals
results["Residual"] = (
    results["Actual_Next_Close"]
    - results["Predicted_Next_Close"]
)

# Create output directory
import os

os.makedirs("visualizations/week4", exist_ok=True)

# ------------------------------------------------------------
# 2. Actual vs Predicted Line Plot
# ------------------------------------------------------------
plt.figure(figsize=(12, 6))

plt.plot(
    results["Date"],
    results["Actual_Next_Close"],
    label="Actual Next-Day Close"
)

plt.plot(
    results["Date"],
    results["Predicted_Next_Close"],
    label="Predicted Next-Day Close"
)

plt.title("NIFTY 50: Actual vs Predicted Next-Day Closing Price")
plt.xlabel("Date")
plt.ylabel("NIFTY 50 Closing Price")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "visualizations/week4/actual_vs_predicted.png",
    dpi=300
)

plt.show()

# ------------------------------------------------------------
# 3. Residuals Over Time
# ------------------------------------------------------------
plt.figure(figsize=(12, 6))

plt.plot(
    results["Date"],
    results["Residual"]
)

plt.axhline(
    y=0,
    linestyle="--"
)

plt.title("Prediction Residuals Over Time")
plt.xlabel("Date")
plt.ylabel("Residual (Actual - Predicted)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "visualizations/week4/residuals_over_time.png",
    dpi=300
)

plt.show()

# ------------------------------------------------------------
# 4. Residual Distribution
# ------------------------------------------------------------
plt.figure(figsize=(10, 6))

plt.hist(
    results["Residual"],
    bins=30
)

plt.title("Distribution of Prediction Residuals")
plt.xlabel("Residual")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(
    "visualizations/week4/residual_distribution.png",
    dpi=300
)

plt.show()

# ------------------------------------------------------------
# 5. Actual vs Predicted Scatter Plot
# ------------------------------------------------------------
plt.figure(figsize=(8, 8))

plt.scatter(
    results["Actual_Next_Close"],
    results["Predicted_Next_Close"],
    alpha=0.7
)

# Perfect prediction reference line
min_value = min(
    results["Actual_Next_Close"].min(),
    results["Predicted_Next_Close"].min()
)

max_value = max(
    results["Actual_Next_Close"].max(),
    results["Predicted_Next_Close"].max()
)

plt.plot(
    [min_value, max_value],
    [min_value, max_value],
    linestyle="--"
)

plt.title("Actual vs Predicted NIFTY 50 Closing Price")
plt.xlabel("Actual Next-Day Close")
plt.ylabel("Predicted Next-Day Close")
plt.tight_layout()

plt.savefig(
    "visualizations/week4/actual_vs_predicted_scatter.png",
    dpi=300
)

plt.show()

print("=" * 70)
print("YUVA INTERN - WEEK 4 VISUALIZATIONS")
print("=" * 70)

print("\nGenerated visualizations:")

print("1. actual_vs_predicted.png")
print("2. residuals_over_time.png")
print("3. residual_distribution.png")
print("4. actual_vs_predicted_scatter.png")

print("\nSaved in:")
print("visualizations/week4/")