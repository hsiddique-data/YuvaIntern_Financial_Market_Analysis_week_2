import pandas as pd
import numpy as np

# ============================================================
# YUVA INTERN - WEEK 3
# EXPLORATORY DATA ANALYSIS & VISUALIZATION
# ============================================================

print("=" * 70)
print("YUVA INTERN - EXPLORATORY DATA ANALYSIS")
print("=" * 70)

# ------------------------------------------------------------
# 1. Load the processed combined dataset
# ------------------------------------------------------------

file_path = "data/processed/financial_market_combined.csv"

df = pd.read_csv(file_path)

print("\nDATASET INFORMATION")
print("-" * 70)

print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

# ------------------------------------------------------------
# 2. Convert Date column
# ------------------------------------------------------------

df["Date"] = pd.to_datetime(df["Date"])

print("\nDATE RANGE")
print("-" * 70)

print(f"Minimum date: {df['Date'].min().date()}")
print(f"Maximum date: {df['Date'].max().date()}")

# ------------------------------------------------------------
# 3. Instruments
# ------------------------------------------------------------

print("\nFINANCIAL INSTRUMENTS")
print("-" * 70)

print(f"Number of instruments: {df['Company'].nunique()}")

print("\nInstruments:")
for company in sorted(df["Company"].unique()):
    print(f"- {company}")

# ------------------------------------------------------------
# 4. Basic data-quality check
# ------------------------------------------------------------

print("\nDATA QUALITY CHECK")
print("-" * 70)

print(f"Duplicate rows: {df.duplicated().sum()}")

print("\nMissing values:")
print(df.isnull().sum())

# ------------------------------------------------------------
# 5. First and last records
# ------------------------------------------------------------

print("\nFIRST 5 RECORDS")
print("-" * 70)
print(df.head())

print("\nLAST 5 RECORDS")
print("-" * 70)
print(df.tail())

print("\n" + "=" * 70)
print("INITIAL EDA COMPLETED")
print("=" * 70)

# ------------------------------------------------------------
# 6. Statistical Analysis
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("STATISTICAL ANALYSIS")
print("=" * 70)

# Numerical columns used for financial analysis
numeric_columns = ["Open", "High", "Low", "Close", "Volume"]

print("\nDESCRIPTIVE STATISTICS")
print("-" * 70)

print(df[numeric_columns].describe())


# ------------------------------------------------------------
# 7. Mean, Median, Mode and Standard Deviation
# ------------------------------------------------------------

print("\nMEAN")
print("-" * 70)
print(df[numeric_columns].mean())


print("\nMEDIAN")
print("-" * 70)
print(df[numeric_columns].median())


print("\nMODE")
print("-" * 70)
print(df[numeric_columns].mode().iloc[0])


print("\nSTANDARD DEVIATION")
print("-" * 70)
print(df[numeric_columns].std())


# ------------------------------------------------------------
# 8. Statistical Summary Table
# ------------------------------------------------------------

statistical_summary = pd.DataFrame({
    "Mean": df[numeric_columns].mean(),
    "Median": df[numeric_columns].median(),
    "Mode": df[numeric_columns].mode().iloc[0],
    "Standard Deviation": df[numeric_columns].std(),
    "Minimum": df[numeric_columns].min(),
    "Maximum": df[numeric_columns].max()
})

print("\nSTATISTICAL SUMMARY")
print("-" * 70)
print(statistical_summary)

# ------------------------------------------------------------
# 9. Financial Return Analysis
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("FINANCIAL RETURN ANALYSIS")
print("=" * 70)

return_series = df["Daily_Return"].dropna()

print("\nDAILY RETURN STATISTICS")
print("-" * 70)

print(f"Mean Daily Return       : {return_series.mean():.6f}")
print(f"Median Daily Return     : {return_series.median():.6f}")
print(f"Standard Deviation      : {return_series.std():.6f}")
print(f"Minimum Daily Return    : {return_series.min():.6f}")
print(f"Maximum Daily Return    : {return_series.max():.6f}")

print(f"\nPositive Return Days    : {(return_series > 0).sum()}")
print(f"Negative Return Days    : {(return_series < 0).sum()}")
print(f"Zero Return Days        : {(return_series == 0).sum()}")


# ------------------------------------------------------------
# 10. Return Distribution
# ------------------------------------------------------------

print("\nRETURN DISTRIBUTION")
print("-" * 70)

print(
    f"25th Percentile         : "
    f"{return_series.quantile(0.25):.6f}"
)

print(
    f"75th Percentile         : "
    f"{return_series.quantile(0.75):.6f}"
)

print(
    f"Return Range            : "
    f"{return_series.max() - return_series.min():.6f}"
)


# ------------------------------------------------------------
# 11. Highest and Lowest Daily Returns
# ------------------------------------------------------------

print("\nEXTREME DAILY RETURNS")
print("-" * 70)

highest_returns = df.loc[
    df["Daily_Return"].nlargest(5).index,
    ["Date", "Company", "Ticker", "Close", "Daily_Return"]
]

lowest_returns = df.loc[
    df["Daily_Return"].nsmallest(5).index,
    ["Date", "Company", "Ticker", "Close", "Daily_Return"]
]

print("\nTop 5 Positive Daily Returns:")
print(highest_returns.to_string(index=False))

print("\nTop 5 Negative Daily Returns:")
print(lowest_returns.to_string(index=False))

# ------------------------------------------------------------
# 12. Instrument-Level Return Analysis
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("INSTRUMENT-LEVEL RETURN ANALYSIS")
print("=" * 70)

instrument_return_stats = (
    df.groupby("Company")["Daily_Return"]
    .agg(
        Mean_Return="mean",
        Median_Return="median",
        Return_Std="std",
        Minimum_Return="min",
        Maximum_Return="max"
    )
    .sort_values("Return_Std", ascending=False)
)

print("\nRETURN STATISTICS BY INSTRUMENT")
print("-" * 70)

print(instrument_return_stats.to_string())


# ------------------------------------------------------------
# 13. Instrument-Level Volatility Analysis
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("VOLATILITY ANALYSIS")
print("=" * 70)

volatility_stats = (
    df.groupby("Company")["Rolling_Volatility_20D"]
    .agg(
        Mean_Volatility="mean",
        Median_Volatility="median",
        Maximum_Volatility="max"
    )
    .sort_values("Mean_Volatility", ascending=False)
)

print("\n20-DAY ROLLING VOLATILITY BY INSTRUMENT")
print("-" * 70)

print(volatility_stats.to_string())

# ------------------------------------------------------------
# 14. Outlier Analysis
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("OUTLIER ANALYSIS")
print("=" * 70)

print("\nOUTLIER STATUS COUNTS")
print("-" * 70)

print(df["Outlier_Status"].value_counts())


# ------------------------------------------------------------
# 15. Outliers by Instrument
# ------------------------------------------------------------

print("\nOUTLIERS BY INSTRUMENT")
print("-" * 70)

outliers_by_company = (
    df.groupby("Company")["Outlier_Status"]
    .apply(lambda x: (x != "Normal").sum())
    .sort_values(ascending=False)
)

print(outliers_by_company.to_string())


# ------------------------------------------------------------
# 16. IQR and Z-Score Outlier Counts
# ------------------------------------------------------------

print("\nIQR OUTLIERS")
print("-" * 70)
print(df["IQR_Outlier"].value_counts())

print("\nZ-SCORE OUTLIERS")
print("-" * 70)
print(df["ZScore_Outlier"].value_counts())


# ------------------------------------------------------------
# 17. Extreme Return Observations
# ------------------------------------------------------------

print("\nEXTREME RETURN OBSERVATIONS")
print("-" * 70)

extreme_returns = df[
    df["Daily_Return"].abs() >= 0.05
].copy()

print(f"Observations with absolute return >= 5%: {len(extreme_returns)}")

print(
    extreme_returns[
        [
            "Date",
            "Company",
            "Ticker",
            "Close",
            "Volume",
            "Daily_Return",
            "Outlier_Status"
        ]
    ]
    .sort_values("Daily_Return")
    .to_string(index=False)
)

# ------------------------------------------------------------
# 18. Initial Hypotheses
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("INITIAL HYPOTHESES")
print("=" * 70)

print("\nHypothesis 1:")
print(
    "Individual stocks are expected to exhibit greater daily-return "
    "volatility than the NIFTY50 index."
)

print("\nHypothesis 2:")
print(
    "Financial instruments with higher average volatility are expected "
    "to experience larger extreme daily returns."
)

print("\nHypothesis 3:")
print(
    "Periods of unusually large daily returns may be associated with "
    "higher trading volumes."
)

print("\nHypothesis 4:")
print(
    "The NIFTY50 is expected to show comparatively smoother price "
    "movements than individual stocks because it represents a diversified "
    "market index."
)

print("\n" + "=" * 70)
print("INITIAL HYPOTHESES DOCUMENTED")
print("=" * 70)

# ============================================================
# KEY EDA INSIGHTS
# ============================================================

print("\n" + "=" * 70)
print("KEY EDA INSIGHTS")
print("=" * 70)

# 1. Highest average return
highest_return_company = (
    df.groupby("Company")["Daily_Return"]
    .mean()
    .idxmax()
)

highest_return = (
    df.groupby("Company")["Daily_Return"]
    .mean()
    .max()
)

print("\n1. HIGHEST AVERAGE DAILY RETURN")
print("-" * 70)
print(
    f"{highest_return_company} recorded the highest average daily "
    f"return of {highest_return:.6f}."
)

# 2. Lowest average return
lowest_return_company = (
    df.groupby("Company")["Daily_Return"]
    .mean()
    .idxmin()
)

lowest_return = (
    df.groupby("Company")["Daily_Return"]
    .mean()
    .min()
)

print("\n2. LOWEST AVERAGE DAILY RETURN")
print("-" * 70)
print(
    f"{lowest_return_company} recorded the lowest average daily "
    f"return of {lowest_return:.6f}."
)

# 3. Highest volatility
highest_volatility_company = (
    df.groupby("Company")["Rolling_Volatility_20D"]
    .mean()
    .idxmax()
)

highest_volatility = (
    df.groupby("Company")["Rolling_Volatility_20D"]
    .mean()
    .max()
)

print("\n3. HIGHEST AVERAGE VOLATILITY")
print("-" * 70)
print(
    f"{highest_volatility_company} had the highest average 20-day "
    f"rolling volatility of {highest_volatility:.6f}."
)

# 4. Lowest volatility
lowest_volatility_company = (
    df.groupby("Company")["Rolling_Volatility_20D"]
    .mean()
    .idxmin()
)

lowest_volatility = (
    df.groupby("Company")["Rolling_Volatility_20D"]
    .mean()
    .min()
)

print("\n4. LOWEST AVERAGE VOLATILITY")
print("-" * 70)
print(
    f"{lowest_volatility_company} had the lowest average 20-day "
    f"rolling volatility of {lowest_volatility:.6f}."
)

# 5. Extreme returns
extreme_count = (
    df["Daily_Return"].abs() >= 0.05
).sum()

print("\n5. EXTREME RETURN OBSERVATIONS")
print("-" * 70)
print(
    f"{extreme_count} observations recorded an absolute daily "
    f"return of at least 5%."
)

# 6. Outliers
outlier_count = (
    df["Outlier_Status"] != "Normal"
).sum()

print("\n6. OUTLIER OBSERVATIONS")
print("-" * 70)
print(
    f"{outlier_count} observations were identified as outliers "
    f"using the combined outlier detection approach."
)

# 7. NIFTY50 comparison
nifty_volatility = (
    df[df["Company"] == "NIFTY50"]["Daily_Return"]
    .std()
)

stock_volatility = (
    df[df["Company"] != "NIFTY50"]
    .groupby("Company")["Daily_Return"]
    .std()
    .mean()
)

print("\n7. NIFTY50 VS INDIVIDUAL STOCK VOLATILITY")
print("-" * 70)
print(
    f"NIFTY50 daily-return standard deviation: "
    f"{nifty_volatility:.6f}"
)

print(
    f"Average individual-stock daily-return standard deviation: "
    f"{stock_volatility:.6f}"
)

if nifty_volatility < stock_volatility:
    print(
        "Observation: NIFTY50 exhibited lower return volatility "
        "than the average individual stock."
    )
else:
    print(
        "Observation: NIFTY50 did not exhibit lower return "
        "volatility than the average individual stock."
    )

print("\n" + "=" * 70)
print("EDA INSIGHTS COMPLETED")
print("=" * 70)

# ============================================================
# HYPOTHESIS VALIDATION
# ============================================================

print("\n" + "=" * 70)
print("HYPOTHESIS VALIDATION")
print("=" * 70)

# ------------------------------------------------------------
# Hypothesis 1
# Individual stocks have greater return volatility than NIFTY50
# ------------------------------------------------------------

nifty_std = (
    df[df["Company"] == "NIFTY50"]["Daily_Return"]
    .std()
)

stock_std = (
    df[df["Company"] != "NIFTY50"]
    .groupby("Company")["Daily_Return"]
    .std()
    .mean()
)

print("\nHypothesis 1:")
print("Individual stocks are expected to exhibit greater daily-return")
print("volatility than the NIFTY50 index.")

print(f"NIFTY50 return standard deviation: {nifty_std:.6f}")
print(f"Average individual-stock return standard deviation: {stock_std:.6f}")

if stock_std > nifty_std:
    print("RESULT: SUPPORTED")
else:
    print("RESULT: NOT SUPPORTED")


# ------------------------------------------------------------
# Hypothesis 2
# Higher volatility associated with larger extreme returns
# ------------------------------------------------------------

instrument_stats = (
    df.groupby("Company")
    .agg(
        Average_Volatility=("Rolling_Volatility_20D", "mean"),
        Maximum_Absolute_Return=("Daily_Return",
                                 lambda x: x.abs().max())
    )
)

hypothesis_2_correlation = instrument_stats[
    ["Average_Volatility", "Maximum_Absolute_Return"]
].corr().iloc[0, 1]

print("\nHypothesis 2:")
print("Financial instruments with higher average volatility are")
print("expected to experience larger extreme daily returns.")

print(
    f"Correlation between average volatility and "
    f"maximum absolute return: {hypothesis_2_correlation:.4f}"
)

if hypothesis_2_correlation > 0:
    print("RESULT: SUPPORTED")
else:
    print("RESULT: NOT SUPPORTED")


# ------------------------------------------------------------
# Hypothesis 3
# Extreme returns associated with higher trading volume
# ------------------------------------------------------------

extreme_returns = df[
    df["Daily_Return"].abs() >= 0.05
]

normal_returns = df[
    df["Daily_Return"].abs() < 0.05
]

extreme_volume = extreme_returns["Volume"].mean()
normal_volume = normal_returns["Volume"].mean()

print("\nHypothesis 3:")
print("Periods of unusually large daily returns may be associated")
print("with higher trading volumes.")

print(f"Average volume during extreme-return days: {extreme_volume:,.2f}")
print(f"Average volume during normal-return days: {normal_volume:,.2f}")

if extreme_volume > normal_volume:
    print("RESULT: SUPPORTED")
else:
    print("RESULT: NOT SUPPORTED")


# ------------------------------------------------------------
# Hypothesis 4
# NIFTY50 smoother than individual stocks
# ------------------------------------------------------------

print("\nHypothesis 4:")
print("NIFTY50 is expected to show comparatively smoother price")
print("movements than individual stocks.")

if nifty_std < stock_std:
    print("RESULT: SUPPORTED")
else:
    print("RESULT: NOT SUPPORTED")


print("\n" + "=" * 70)
print("HYPOTHESIS VALIDATION COMPLETED")
print("=" * 70)