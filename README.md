# Financial Market Analysis: Data Wrangling, EDA and Visualization

## Project Overview

This repository contains the ongoing **YUVA Intern Financial Market Analysis** project. The project focuses on acquiring, cleaning, transforming, validating, analyzing, and visualizing historical financial-market data for NIFTY 50 and selected NSE-listed companies.

The project has progressed through data acquisition, data wrangling, feature engineering, outlier detection, dataset validation, exploratory data analysis, statistical analysis, hypothesis validation, and visualization.

**Project Status:** 🟢 Week 3 Completed | Week 4 Upcoming

---

## YUVA Internship Context

This project is being developed as part of the **YUVA Intern** programme.

### Completed Internship Tasks

* **Week 1:** Project Planning and Data Acquisition Plan
* **Week 2:** Data Wrangling and Processing
* **Week 3:** Exploratory Data Analysis and Visualization

---

# Week 1: Project Planning and Data Acquisition Plan

Week 1 established the foundation for the Financial Market Analysis project before implementation began. The planning phase defined the analysis objectives, identified suitable financial data sources, selected the financial instruments and required market fields, and outlined the complete data-processing workflow.

## Week 1 Objectives

* Define the overall scope of the Financial Market Analysis project.
* Identify reliable sources for historical financial-market data.
* Evaluate possible data sources such as APIs, publicly available datasets, and financial-data platforms.
* Select NIFTY 50 and a set of NSE-listed companies for analysis.
* Define required market fields: Date, Open, High, Low, Close, Adjusted Close, Volume, Company, and Ticker.
* Plan the data acquisition, cleaning, transformation, validation, and analysis workflow.
* Establish a structured project directory for raw data, processed data, source code, reports, notebooks, and visualizations.
* Document the planned methodology before beginning the data-wrangling stage.

## Planned Data Sources

The Week 1 planning phase considered publicly available financial-data sources and APIs suitable for historical market-price data.

The project ultimately uses the `yfinance` Python package for historical market-data acquisition.

## Selected Instruments

* NIFTY 50
* Bharti Airtel
* HDFC Bank
* ITC
* Larsen & Toubro
* Maruti Suzuki
* NTPC
* Reliance Industries
* Sun Pharma
* TCS
* Titan Company

## Planned Workflow

```text
Project Planning
       ↓
Data Source Identification
       ↓
Instrument Selection
       ↓
Data Acquisition
       ↓
Initial Data Assessment
       ↓
Data Cleaning & Transformation
       ↓
Feature Engineering
       ↓
Outlier Detection & Flagging
       ↓
Data Structuring
       ↓
Final Validation
       ↓
Exploratory Data Analysis
       ↓
Statistical Analysis
       ↓
Hypothesis Validation
       ↓
Data Visualization
```

# Week 2: Data Wrangling and Processing

## Week 2 Objective

Create analysis-ready financial-market datasets from the collected raw data while preserving data quality, documenting transformations, detecting outliers, and validating the combined output.

## Week 2 Completed Work

* Data acquisition for NIFTY 50 and ten selected NSE-listed companies.
* Initial assessment of raw CSV files.
* Data cleaning and financial-consistency checks.
* Feature engineering for:

  * Daily returns
  * 20-day moving averages
  * 50-day moving averages
  * 20-day rolling volatility
  * Normalized prices
  * Missing-value assessment.
* Outlier detection using IQR and Z-score methods.
* Row-level outlier flagging.
* Data structuring and dataset combination.
* Final validation of the combined dataset.

## Week 2 Dataset Summary

The project contains:

* 11 financial instruments
* 11 raw CSV datasets
* 11 processed CSV datasets
* 13,625 combined observations
* 17 columns
* Date range: 16 August 2021 to 14 August 2026

The processed combined dataset contains:

* Date
* Company
* Ticker
* Open
* High
* Low
* Close
* Adj Close
* Volume
* Daily_Return
* MA_20
* MA_50
* Rolling_Volatility_20D
* Normalized_Price
* IQR_Outlier
* ZScore_Outlier
* Outlier_Status

## Data Cleaning and Feature Engineering

For each raw file, the cleaning workflow:

* Converts Date to datetime.
* Removes invalid-date rows.
* Removes fully duplicated rows when found.
* Sorts records chronologically.
* Checks OHLC relationships.
* Checks for negative trading volume.
* Creates Daily_Return from percentage changes in Adj Close.
* Creates MA_20 and MA_50.
* Creates Rolling_Volatility_20D.
* Creates Normalized_Price, rebased to 100 using the first adjusted-close price.

## Missing-Value Handling

Financial values are not artificially imputed.

Missing values in derived features are retained when they occur naturally during their calculation warm-up periods.

The combined dataset contains:

| Column                 | Missing Values |
| ---------------------- | -------------: |
| Daily_Return           |             11 |
| MA_20                  |            209 |
| MA_50                  |            539 |
| Rolling_Volatility_20D |            220 |

These missing values correspond primarily to the initial periods required to calculate the respective rolling and return-based features.

## Outlier Detection

Outliers were detected using two methods:

### IQR Method

Values outside:

```text
Q1 - 1.5 × IQR
Q3 + 1.5 × IQR
```

were flagged as IQR outliers.

### Z-Score Method

Observations with:

```text
|Z-score| > 3
```

were flagged as Z-score outliers.

The final dataset contains:

* 552 IQR outliers
* 173 Z-score outliers
* 173 observations flagged by both methods
* 379 observations flagged only by IQR
* 13,073 normal observations

---

# Week 3: Exploratory Data Analysis and Visualization

## Week 3 Objective

The objective of Week 3 was to perform exploratory data analysis on the validated financial-market dataset, identify statistical patterns and relationships, investigate returns and volatility, analyze outliers, validate initial hypotheses, and communicate findings through visualizations.

## Week 3 Completed Work

* Dataset profiling
* Data-quality assessment
* Descriptive statistical analysis
* Daily-return analysis
* Instrument-level return analysis
* Volatility analysis
* Outlier analysis
* Extreme-return analysis
* Trading-volume analysis
* Correlation analysis
* Hypothesis formulation
* Hypothesis validation
* Eight financial-market visualizations
* EDA report documentation

## EDA Dataset Information

The Week 3 analysis was performed on:

* Rows: 13,625
* Columns: 17
* Instruments: 11
* Date Range: 2021-08-16 to 2026-08-14
* Duplicate Rows: 0

## Financial Instruments Analyzed

* Bharti Airtel
* HDFC Bank
* ITC
* Larsen & Toubro
* Maruti Suzuki
* NIFTY50
* NTPC
* Reliance Industries
* Sun Pharma
* TCS
* Titan Company

## Week 3 Statistical Analysis

### Overall Daily Return Statistics

| Metric               |     Value |
| -------------------- | --------: |
| Mean Daily Return    |  0.000615 |
| Median Daily Return  |  0.000305 |
| Standard Deviation   |  0.013794 |
| Minimum Daily Return | -0.154543 |
| Maximum Daily Return |  0.106023 |
| Positive Return Days |     6,962 |
| Negative Return Days |     6,569 |
| Zero Return Days     |        83 |

The overall dataset shows a slightly positive average daily return, while the standard deviation indicates meaningful day-to-day market variability.

## Highest Average Daily Return

NTPC recorded the highest average daily return:

**0.001123**

## Lowest Average Daily Return

TCS recorded the lowest average daily return:

**-0.000098**

## Highest Average Volatility

NTPC recorded the highest average 20-day rolling volatility:

**0.015036**

## Lowest Average Volatility

NIFTY50 recorded the lowest average 20-day rolling volatility:

**0.008164**

This supports the observation that the diversified NIFTY50 index generally exhibited smoother return behavior than individual stocks.

## Extreme Return Analysis

A total of:

**88 observations**

recorded an absolute daily return of at least 5%.

### Largest Positive Daily Return

The largest positive daily return was recorded by:

**Titan Company**

Date: 2021-10-07

Daily Return: **10.6023%**

### Largest Negative Daily Return

The largest negative daily return was recorded by:

**NTPC**

Date: 2024-06-04

Daily Return: **-15.4543%**

Other major negative-return observations included Larsen & Toubro, ITC, HDFC Bank, and TCS.

## Instrument-Level Volatility

The average 20-day rolling volatility by instrument showed:

| Instrument          | Mean 20-Day Volatility |
| ------------------- | ---------------------: |
| NTPC                |               0.015036 |
| Larsen & Toubro     |               0.014551 |
| Titan Company       |               0.014473 |
| Maruti Suzuki       |               0.014011 |
| Reliance Industries |               0.013534 |
| TCS                 |               0.013501 |
| Bharti Airtel       |               0.013220 |
| HDFC Bank           |               0.012388 |
| Sun Pharma          |               0.012166 |
| ITC                 |               0.011969 |
| NIFTY50             |               0.008164 |

NTPC exhibited the highest average volatility, while NIFTY50 exhibited the lowest.

## Outlier Analysis

The combined outlier-detection approach identified:

* 13,073 Normal observations
* 379 IQR Only observations
* 173 Both Methods observations

Total observations identified as outliers:

**552**

### Outliers by Instrument

| Instrument          | Outlier Observations |
| ------------------- | -------------------: |
| Maruti Suzuki       |                   61 |
| TCS                 |                   61 |
| Larsen & Toubro     |                   57 |
| HDFC Bank           |                   56 |
| Titan Company       |                   56 |
| Bharti Airtel       |                   53 |
| Reliance Industries |                   50 |
| NIFTY50             |                   44 |
| Sun Pharma          |                   42 |
| ITC                 |                   40 |
| NTPC                |                   32 |

# Week 3 Hypothesis Validation

Four initial hypotheses were formulated and tested.

## Hypothesis 1

Individual stocks are expected to exhibit greater daily-return volatility than the NIFTY50 index.

### Results:

* NIFTY50 Return Standard Deviation: 0.008713
* Average Individual-Stock Return Standard Deviation: 0.014158

**Result: SUPPORTED**

Individual stocks exhibited greater return volatility than the NIFTY50.

## Hypothesis 2

Financial instruments with higher average volatility are expected to experience larger extreme daily returns.

Correlation between average volatility and maximum absolute return:

**0.6540**

**Result: SUPPORTED**

The positive correlation indicates a moderate relationship between average volatility and extreme return magnitude.

## Hypothesis 3

Periods of unusually large daily returns may be associated with higher trading volumes.

Average volume during extreme-return days:

**30,076,562.09**

Average volume during normal-return days:

**7,873,890.52**

**Result: SUPPORTED**

Extreme-return days were associated with substantially higher trading volume than normal-return days.

## Hypothesis 4

NIFTY50 is expected to show comparatively smoother price movements than individual stocks because it represents a diversified market index.

The NIFTY50 exhibited lower return volatility than the individual stocks analyzed.

**Result: SUPPORTED**

## Key EDA Insights

The Week 3 analysis produced the following major findings:

* NTPC recorded the highest average daily return at 0.001123.
* TCS recorded the lowest average daily return at -0.000098.
* NTPC had the highest average 20-day rolling volatility at 0.015036.
* NIFTY50 had the lowest average volatility at 0.008164.
* 88 observations recorded absolute daily returns of at least 5%.
* 552 observations were identified as outliers using the combined IQR and Z-score approach.
* NIFTY50 had lower return volatility than the average individual stock.
* Extreme-return days had substantially higher trading volume than normal-return days.
* The relationship between average volatility and maximum absolute return was positive, with a correlation of 0.6540.
* All four initial hypotheses were supported by the analysis.

# Week 3 Visualizations

Eight visualizations were created to communicate the financial-market patterns identified during EDA.

## 1. Closing Price Trends

`visualizations/closing_price_trends.png`

Shows historical closing-price movements across the selected financial instruments.

## 2. Daily Return Distribution

`visualizations/daily_return_distribution.png`

Shows the distribution of daily returns and helps identify the spread and extreme-return behavior.

## 3. Average Volatility by Instrument

`visualizations/average_volatility_by_instrument.png`

Compares average 20-day rolling volatility across the financial instruments.

## 4. Average Daily Return by Instrument

`visualizations/average_daily_return_by_instrument.png`

Compares the average daily return across instruments.

## 5. Average Trading Volume by Instrument

`visualizations/average_trading_volume_by_instrument.png`

Compares average trading volume among the selected instruments.

## 6. Outliers by Instrument

`visualizations/outliers_by_instrument.png`

Shows the number of detected outlier observations for each instrument.

## 7. Extreme Daily Returns

`visualizations/extreme_daily_returns.png`

Highlights observations with unusually large positive or negative daily returns.

## 8. Correlation Heatmap

`visualizations/correlation_heatmap.png`

Shows relationships between selected numerical financial variables.

# Project Structure

```text
data/
├── raw/
│   ├── Bharti_Airtel_raw.csv
│   ├── HDFC_Bank_raw.csv
│   ├── ITC_raw.csv
│   ├── Larsen_&_Toubro_raw.csv
│   ├── Maruti_Suzuki_raw.csv
│   ├── NIFTY50_raw.csv
│   ├── NTPC_raw.csv
│   ├── Reliance_Industries_raw.csv
│   ├── Sun_Pharma_raw.csv
│   ├── TCS_raw.csv
│   └── Titan_Company_raw.csv
│
└── processed/
    ├── *_processed.csv
    ├── financial_market_combined.csv
    └── outlier_summary.csv


notebooks/
└── .gitkeep


reports/
├── YuvaIntern_Week1_Financial_Market_Analysis_Project_Plan.docx
├── YuvaIntern_Week2_Data_Wrangling_and_Processing_Report.docx
└── YuvaIntern_Week3_Exploratory_Data_Analysis_Report.docx


src/
├── data_acquisition.py
├── initial_assessment.py
├── data_cleaning.py
├── outlier_detection.py
├── add_outlier_flags.py
├── data_structuring.py
├── final_validation.py
├── eda_analysis.py
└── visualizations.py


visualizations/
├── average_daily_return_by_instrument.png
├── average_trading_volume_by_instrument.png
├── average_volatility_by_instrument.png
├── closing_price_trends.png
├── correlation_heatmap.png
├── daily_return_distribution.png
├── extreme_daily_returns.png
└── outliers_by_instrument.png


README.md
requirements.txt
.gitignore
```

# Technologies and Libraries

* Python
* pandas
* NumPy
* Matplotlib
* Seaborn
* yfinance
* Git
* GitHub
* Microsoft Word / DOCX

# Complete Data Analysis Workflow

```text
Project Planning
       ↓
Data Source Identification
       ↓
Instrument Selection
       ↓
Data Acquisition
       ↓
Initial Data Assessment
       ↓
Data Cleaning
       ↓
Feature Engineering
       ↓
Outlier Detection
       ↓
Outlier Flagging
       ↓
Data Structuring
       ↓
Final Validation
       ↓
Exploratory Data Analysis
       ↓
Statistical Analysis
       ↓
Hypothesis Formulation
       ↓
Hypothesis Validation
       ↓
Data Visualization
       ↓
Financial Insights
```

# Source Code

## Data Acquisition

`src/data_acquisition.py`

Downloads historical financial-market data using yfinance.

## Data Assessment

`src/initial_assessment.py`

Profiles the raw datasets and reports schema, data types, missing values, duplicates, and sample records.

## Data Cleaning

`src/data_cleaning.py`

Cleans raw financial datasets and performs feature engineering.

## Outlier Detection

`src/outlier_detection.py`

Detects return outliers using IQR and Z-score methods.

## Outlier Flagging

`src/add_outlier_flags.py`

Adds row-level outlier flags and classifications.

## Data Structuring

`src/data_structuring.py`

Combines the processed instrument-level datasets into a single financial-market dataset.

## Final Validation

`src/final_validation.py`

Validates the combined dataset for structure, duplicates, missing values, numeric validity, and financial consistency.

## Exploratory Data Analysis

`src/eda_analysis.py`

Performs:

* Dataset profiling
* Descriptive statistics
* Return analysis
* Volatility analysis
* Outlier analysis
* Extreme-return analysis
* Instrument-level comparisons
* Hypothesis validation
* Key insight generation

## Visualization

`src/visualizations.py`

Generates eight financial-market visualizations from the processed dataset.

# How to Run

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

From the repository root, run the processing workflow:

```bash
python src/data_acquisition.py
python src/initial_assessment.py
python src/data_cleaning.py
python src/outlier_detection.py
python src/add_outlier_flags.py
python src/data_structuring.py
python src/final_validation.py
```

Run Week 3 EDA:

```bash
python src/eda_analysis.py
```

Generate the visualizations:

```bash
python src/visualizations.py
```

The generated charts will be saved inside:

```text
visualizations/
```

# Output Files

## Processed Data

`data/processed/<instrument>_processed.csv`

Cleaned, enriched, and outlier-flagged instrument datasets.

## Outlier Summary

`data/processed/outlier_summary.csv`

Per-instrument outlier statistics.

## Combined Dataset

`data/processed/financial_market_combined.csv`

Combined financial-market dataset containing 13,625 observations and 17 columns.

## Week 3 Report

`reports/YuvaIntern_Week3_Exploratory_Data_Analysis_Report.docx`

Detailed EDA, statistical analysis, hypothesis validation, and visualization report.

# Notes About Raw and Processed Data

* `data/raw/` contains source CSV files downloaded by the acquisition script.
* `data/processed/` contains outputs generated by the processing workflow.
* The CSV files are intentionally tracked because they are part of the internship deliverable.
* The visualizations generated during Week 3 are also tracked as project outputs.
* Derived financial features such as moving averages and rolling volatility naturally contain initial missing values due to their calculation windows.
* No predictive machine-learning model is used in the current stage of this project.

# Future Improvements

Potential future extensions include:

* Add automated unit and data-quality tests.
* Parameterize tickers, date ranges, and output paths through configuration.
* Add interactive dashboards using Power BI or Plotly.
* Perform deeper sector-level analysis.
* Analyze relationships between market returns and trading volume.
* Investigate volatility clustering.
* Add additional technical indicators.
* Build predictive machine-learning models in a later stage if required.
* Create an interactive financial analytics dashboard.
* Add automated report generation.
* Improve reproducibility using a locked Python environment.

# Attribution

YUVA Intern — Financial Market Analysis

Completed:

* Week 1 — Project Planning and Data Acquisition Plan
* Week 2 — Data Wrangling and Processing
* Week 3 — Exploratory Data Analysis and Visualization

Historical market data is obtained through the yfinance Python package using the acquisition workflow implemented in this repository.

# Author

**SIDDIQUE H**

BCA Student | Data Analytics Enthusiast

## Focus Areas

* Data Analytics
* Python
* SQL
* Excel
* Power BI
* Statistics
* Machine Learning
* Generative AI
* ETL
* Data Visualization

# Project Progress

| Week   | Task                                     | Status      |
| ------ | ---------------------------------------- | ----------- |
| Week 1 | Project Planning & Data Acquisition Plan | ✅ Completed |
| Week 2 | Data Wrangling & Processing              | ✅ Completed |
| Week 3 | EDA & Visualization                      | ✅ Completed |
| Week 4 | Next Internship Task                     | ⏳ Upcoming  |

**Current milestone: 3/4 weeks completed. 🚀**
