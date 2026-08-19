import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ============================================================
# YUVA INTERN - WEEK 3
# FINANCIAL MARKET EDA VISUALIZATIONS
# ============================================================

print("=" * 70)
print("YUVA INTERN - FINANCIAL MARKET VISUALIZATIONS")
print("=" * 70)

# ------------------------------------------------------------
# 1. Load processed dataset
# ------------------------------------------------------------

file_path = "data/processed/financial_market_combined.csv"

df = pd.read_csv(file_path)

df["Date"] = pd.to_datetime(df["Date"])

# Sort data chronologically for each financial instrument
df = df.sort_values(["Company", "Date"]).reset_index(drop=True)

# ------------------------------------------------------------
# 2. Create output directory
# ------------------------------------------------------------

output_dir = Path("visualizations")
output_dir.mkdir(parents=True, exist_ok=True)

print(f"\nVisualization output directory: {output_dir}")

# ------------------------------------------------------------
# 3. Closing Price Trends
# ------------------------------------------------------------

plt.figure(figsize=(14, 7))

for company in df["Company"].unique():
    company_data = df[df["Company"] == company]

    plt.plot(
        company_data["Date"],
        company_data["Close"],
        label=company
    )

plt.title("Closing Price Trends Across Financial Instruments")
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.legend(
    bbox_to_anchor=(1.05, 1),
    loc="upper left"
)
plt.grid(True, alpha=0.3)
plt.tight_layout()

output_path = output_dir / "closing_price_trends.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print(f"Saved: {output_path}")

# ------------------------------------------------------------
# 4. Completion Message
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("FIRST VISUALIZATION COMPLETED")
print("=" * 70)

# ------------------------------------------------------------
# 4. Daily Return Distribution
# ------------------------------------------------------------

plt.figure(figsize=(12, 7))

plt.hist(
    df["Daily_Return"].dropna(),
    bins=50,
    edgecolor="black"
)

plt.title("Distribution of Daily Returns")
plt.xlabel("Daily Return")
plt.ylabel("Frequency")
plt.grid(True, alpha=0.3)
plt.tight_layout()

output_path = output_dir / "daily_return_distribution.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print(f"Saved: {output_path}")

# ------------------------------------------------------------
# 5. Average Volatility by Instrument
# ------------------------------------------------------------

volatility_data = (
    df.groupby("Company")["Rolling_Volatility_20D"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 7))

volatility_data.plot(kind="bar")

plt.title("Average 20-Day Rolling Volatility by Instrument")
plt.xlabel("Financial Instrument")
plt.ylabel("Average Rolling Volatility (20D)")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

output_path = output_dir / "average_volatility_by_instrument.png"

plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close()

print(f"Saved: {output_path}")

print("\n" + "=" * 70)
print("THIRD VISUALIZATION COMPLETED")
print("=" * 70)

# ------------------------------------------------------------
# 6. Average Daily Return by Instrument
# ------------------------------------------------------------

return_data = (
    df.groupby("Company")["Daily_Return"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 7))

return_data.plot(kind="bar")

plt.title("Average Daily Return by Financial Instrument")
plt.xlabel("Financial Instrument")
plt.ylabel("Average Daily Return")
plt.xticks(rotation=45, ha="right")
plt.axhline(0, linewidth=1)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

output_path = output_dir / "average_daily_return_by_instrument.png"

plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close()

print(f"Saved: {output_path}")

print("\n" + "=" * 70)
print("FOURTH VISUALIZATION COMPLETED")
print("=" * 70)

# ------------------------------------------------------------
# 7. Average Trading Volume by Instrument
# ------------------------------------------------------------

volume_data = (
    df.groupby("Company")["Volume"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 7))

volume_data.plot(kind="bar")

plt.title("Average Trading Volume by Financial Instrument")
plt.xlabel("Financial Instrument")
plt.ylabel("Average Trading Volume")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

output_path = output_dir / "average_trading_volume_by_instrument.png"

plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close()

print(f"Saved: {output_path}")

print("\n" + "=" * 70)
print("FIFTH VISUALIZATION COMPLETED")
print("=" * 70)

# ------------------------------------------------------------
# 8. Outliers by Instrument
# ------------------------------------------------------------

outlier_data = (
    df[df["Outlier_Status"] != "Normal"]
    .groupby("Company")
    .size()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 7))

outlier_data.plot(kind="bar")

plt.title("Outlier Observations by Financial Instrument")
plt.xlabel("Financial Instrument")
plt.ylabel("Number of Outlier Observations")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

output_path = output_dir / "outliers_by_instrument.png"

plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close()

print(f"Saved: {output_path}")

print("\n" + "=" * 70)
print("SIXTH VISUALIZATION COMPLETED")
print("=" * 70)

# ------------------------------------------------------------
# 9. Extreme Daily Returns
# ------------------------------------------------------------

extreme_returns = df[
    df["Daily_Return"].abs() >= 0.05
].copy()

extreme_returns = extreme_returns.sort_values("Daily_Return")

plt.figure(figsize=(14, 8))

plt.barh(
    extreme_returns["Company"].astype(str) + " - " +
    extreme_returns["Date"].dt.strftime("%Y-%m-%d"),
    extreme_returns["Daily_Return"]
)

plt.title("Extreme Daily Returns (Absolute Return ≥ 5%)")
plt.xlabel("Daily Return")
plt.ylabel("Instrument and Date")
plt.axvline(0, linewidth=1)
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

output_path = output_dir / "extreme_daily_returns.png"

plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close()

print(f"Saved: {output_path}")

print("\n" + "=" * 70)
print("SEVENTH VISUALIZATION COMPLETED")
print("=" * 70)

# ------------------------------------------------------------
# 10. Correlation Heatmap
# ------------------------------------------------------------

correlation_columns = [
    "Open",
    "High",
    "Low",
    "Close",
    "Volume",
    "Daily_Return",
    "MA_20",
    "MA_50",
    "Rolling_Volatility_20D",
    "Normalized_Price"
]

correlation_matrix = df[correlation_columns].corr()

plt.figure(figsize=(12, 9))

plt.imshow(
    correlation_matrix,
    interpolation="nearest",
    aspect="auto"
)

plt.colorbar()

plt.xticks(
    range(len(correlation_columns)),
    correlation_columns,
    rotation=45,
    ha="right"
)

plt.yticks(
    range(len(correlation_columns)),
    correlation_columns
)

plt.title("Correlation Matrix of Financial Market Variables")

plt.tight_layout()

output_path = output_dir / "correlation_heatmap.png"

plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close()

print(f"Saved: {output_path}")

print("\n" + "=" * 70)
print("EIGHTH VISUALIZATION COMPLETED")
print("=" * 70)