# Financial Market Analysis: Data Wrangling, EDA and Visualization

## Project Overview

This repository contains the ongoing **YUVA Intern Financial Market Analysis** project. The project focuses on acquiring, cleaning, transforming, validating, analyzing, and visualizing historical financial-market data for NIFTY 50 and selected NSE-listed companies.

The project has progressed through data acquisition, data wrangling, feature engineering, outlier detection, dataset validation, exploratory data analysis, statistical analysis, hypothesis validation, and visualization.


**Project Status:** 🟢 Week 4 Completed | Final Predictive Modeling & Performance Evaluation


---

## YUVA Internship Context

This project is being developed as part of the **YUVA Intern** programme.

### Completed Internship Tasks

* **Week 1:** Project Planning and Data Acquisition Plan
* **Week 2:** Data Wrangling and Processing
* **Week 3:** Exploratory Data Analysis and Visualization
* **Week 4:** Predictive Modeling and Performance Evaluation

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

# Week 4: Predictive Modeling and Performance Evaluation

## Week 4 Objective

The objective of Week 4 was to develop and evaluate a predictive machine-learning model for forecasting the next trading day's NIFTY 50 closing price using historical market data and engineered financial features.

The final stage integrated the data preparation, feature engineering, and exploratory analysis completed during Weeks 1–3 into a complete predictive modeling workflow.

## Week 4 Completed Work

* Prepared the NIFTY 50 dataset for predictive modeling.
* Selected NIFTY 50 as the target financial instrument.
* Created a next-trading-day closing-price prediction target.
* Engineered lag-based and technical features.
* Selected 11 predictive features.
* Removed observations with unavailable rolling and lag features.
* Created a modeling dataset containing 1,185 observations.
* Split the dataset chronologically into training and testing sets.
* Used an 80/20 train-test split without shuffling.
* Trained a Linear Regression model.
* Generated predictions for the test period.
* Evaluated model performance using MAE, MSE, RMSE, R², and MAPE.
* Compared the model against a simple previous-close baseline.
* Performed residual and prediction-error analysis.
* Generated four predictive-model visualizations.
* Saved test-set predictions.
* Performed final technical validation of all Week 4 outputs.
* Created the final Week 4 predictive-modeling report.

## Week 4 Modeling Dataset

The predictive modeling stage used NIFTY 50 observations from the processed financial-market dataset.

### Original NIFTY 50 Dataset

* Observations: 1,235
* Date Range: 2021-08-16 to 2026-08-14
* Columns: 17

### Modeling Dataset

After removing observations required for rolling and lag-feature warm-up periods:

* Modeling observations: 1,185
* Modeling columns: 13
* Missing values: 0
* Duplicate rows: 0
* Modeling period: 2021-10-27 to 2026-08-13

## Target Variable

The prediction target was:

**Next_Close**

`Next_Close` represents the closing price of the next trading day.

This target was selected because forecasting the next trading day's closing price provides a clear predictive-financial objective and allows the model to use information available from the current and previous trading sessions.

## Features Used

The Linear Regression model used 11 features:

* Open
* High
* Low
* Volume
* Daily_Return
* MA_20
* MA_50
* Rolling_Volatility_20D
* Close_Lag_1
* Close_Lag_5
* Close_Lag_10

### Feature Categories

**Market Price Features**

* Open
* High
* Low

**Trading Activity**

* Volume

**Return and Volatility Features**

* Daily_Return
* Rolling_Volatility_20D

**Technical Indicators**

* MA_20
* MA_50

**Lag Features**

* Close_Lag_1
* Close_Lag_5
* Close_Lag_10

The lag features provide historical closing-price information, while moving averages and volatility features provide information about recent market trends and variability.

# Week 4 Data Splitting

A chronological train-test split was used instead of random shuffling because financial time-series data is ordered in time.

Randomly shuffling financial observations could introduce future information into the training dataset and produce an unrealistic evaluation.

## Split Strategy

**Training:** 80%

**Testing:** 20%

**Data shuffled:** No

### Training Dataset

* Observations: 948
* Percentage: 80%
* Start Date: 2021-10-27
* End Date: 2025-08-26

### Testing Dataset

* Observations: 237
* Percentage: 20%
* Start Date: 2025-08-28
* End Date: 2026-08-13

This chronological structure ensures that the model is trained on earlier observations and evaluated on later unseen observations.

# Week 4 Model Development

## Model Selected

**Linear Regression**

Linear Regression was selected as a basic and interpretable predictive model suitable for the internship requirement.

The model estimates the relationship between the selected financial features and the next trading day's NIFTY 50 closing price.

## Model Configuration

* Algorithm: Linear Regression
* Training observations: 948
* Testing observations: 237
* Number of features: 11
* Target: Next_Close

No random shuffling was applied during the train-test split.

## Model Training

The model was trained using the 948 observations in the chronological training dataset.

The trained model was then used to predict the next trading day's NIFTY 50 closing price for the 237 observations in the test dataset.

The prediction results were saved to:

`data/processed/week4_predictions.csv`

# Week 4 Performance Evaluation

The model was evaluated using several regression metrics.

| Metric |      Result |
| ------ | ----------: |
| MAE    |    161.3618 |
| MSE    | 47,994.0802 |
| RMSE   |    219.0755 |
| R²     |      0.9492 |
| MAPE   |     0.6604% |

## Interpretation

### Mean Absolute Error

The MAE was **161.3618**, meaning that the model's predictions differed from the actual next-day closing price by approximately 161.36 NIFTY 50 points on average.

### Mean Squared Error

The MSE was **47,994.0802**. MSE gives greater weight to larger prediction errors and is therefore useful for identifying the impact of substantial forecasting errors.

### Root Mean Squared Error

The RMSE was **219.0755** NIFTY 50 points.

The RMSE is higher than the MAE because larger prediction errors have a stronger influence on RMSE.

### R² Score

The model achieved an **R² score of 0.9492**.

This indicates that approximately 94.92% of the variation in the test-set target values was explained by the fitted Linear Regression model.

### MAPE

The model achieved a **MAPE of 0.6604%**, indicating a relatively small average percentage difference between predicted and actual next-day closing prices.

# Baseline Comparison

A simple baseline was created using:

**Today's Close = Tomorrow's Prediction**

The baseline performance was:

| Metric | Linear Regression |    Baseline |
| ------ | ----------------: | ----------: |
| MAE    |          161.3618 |    149.7240 |
| MSE    |       47,994.0802 | 40,926.3104 |
| RMSE   |          219.0755 |    202.3025 |
| R²     |            0.9492 |      0.9567 |

The baseline produced lower MAE, MSE, and RMSE and a higher R² score than the Linear Regression model.

Therefore, although the Linear Regression model achieved strong predictive performance, **it did not outperform the simple previous-close baseline on this test period**.

This comparison is an important limitation and demonstrates why predictive models should be evaluated against appropriate benchmark strategies rather than relying only on absolute performance metrics.

# Additional Model Analysis

Additional evaluation was performed to understand the prediction behavior.

* Actual vs predicted correlation: **0.9743**
* Predictions within ±1%: **79.32%**
* Predictions within ±2%: **96.62%**
* Mean residual: **-10.6508**
* Median residual: **4.3931**
* Residual standard deviation: **219.2796**

The high actual-versus-predicted correlation indicates that the model captured the overall movement of the NIFTY 50 closing price effectively.

The majority of predictions were also within a relatively small percentage range of the actual values.

However, the residual analysis shows that some periods produced substantially larger forecasting errors.

# Largest Prediction Errors

The largest absolute prediction errors occurred during periods of significant market movement.

| Date       | Actual Next Close | Predicted Next Close | Absolute Error |
| ---------- | ----------------: | -------------------: | -------------: |
| 2026-04-07 |         23,997.35 |            23,079.50 |         917.85 |
| 2026-03-20 |         22,512.65 |            23,342.06 |         829.41 |
| 2026-03-18 |         23,002.15 |            23,828.63 |         826.48 |
| 2026-02-02 |         25,727.55 |            25,014.35 |         713.21 |
| 2026-03-25 |         22,819.60 |            23,456.46 |         636.86 |

These larger errors demonstrate that the model has difficulty capturing sudden market movements and short-term regime changes.

# Week 4 Visualizations

Four visualizations were generated to evaluate model behavior.

## 1. Actual vs Predicted

`visualizations/week4/actual_vs_predicted.png`

Compares the actual next-day NIFTY 50 closing prices with the model's predicted values over the testing period.

## 2. Residuals Over Time

`visualizations/week4/residuals_over_time.png`

Shows how prediction errors changed throughout the testing period and helps identify periods of unusually large errors.

## 3. Residual Distribution

`visualizations/week4/residual_distribution.png`

Shows the distribution of prediction residuals and helps evaluate the overall error behavior of the model.

## 4. Actual vs Predicted Scatter

`visualizations/week4/actual_vs_predicted_scatter.png`

Displays the relationship between actual and predicted closing prices. The strong correlation indicates that predictions generally followed the overall direction and level of the actual values.

# Week 4 Output Files

## Prediction Results

`data/processed/week4_predictions.csv`

Contains the actual and predicted next-trading-day NIFTY 50 closing prices for the 237 test observations.

## Week 4 Visualizations

`visualizations/week4/actual_vs_predicted.png`

`visualizations/week4/residuals_over_time.png`

`visualizations/week4/residual_distribution.png`

`visualizations/week4/actual_vs_predicted_scatter.png`

## Week 4 Report

`reports/YuvaIntern_Week4_Predictive_Modeling_and_Performance_Evaluation_Report.docx`

Contains the detailed predictive-modeling methodology, data splitting strategy, model development, performance metrics, analysis, limitations, and conclusions.

# Week 4 Source Code

## Data Preparation

`src/week4_data_preparation.py`

Loads and validates the NIFTY 50 data required for predictive modeling.

## Feature Engineering

`src/week4_feature_engineering.py`

Creates the predictive features and the `Next_Close` target variable.

## Data Splitting

`src/week4_data_split.py`

Performs the chronological 80/20 train-test split without shuffling.

## Model Training

`src/week4_model_training.py`

Trains the Linear Regression model using the selected financial features.

## Model Evaluation

`src/week4_model_evaluation.py`

Calculates MAE, MSE, RMSE, R², and MAPE.

## Model Analysis

`src/week4_model_analysis.py`

Compares model performance with the previous-close baseline and performs additional residual and prediction analysis.

## Visualizations

`src/week4_visualizations.py`

Generates the four Week 4 model-performance visualizations.

## Final Validation

`src/week4_final_validation.py`

Performs final technical validation of the Week 4 dataset, prediction file, model metrics, and visualization outputs.

# Week 4 Validation

The final validation script successfully confirmed:

* Required processed dataset available.
* Prediction file available.
* Four Week 4 visualizations available.
* 1,185 modeling observations available.
* 13 modeling columns available.
* Zero missing values in the modeling dataset.
* Zero duplicate rows.
* 948 training observations.
* 237 testing observations.
* Chronological 80/20 split.
* No data shuffling.
* 11 predictive features.
* `Next_Close` target.
* 237 prediction rows.
* Zero missing prediction values.
* Linear Regression model metrics successfully generated.

**Final Validation Status: PASS**

# Week 4 Limitations and Improvements

The Linear Regression model achieved strong statistical performance, but the baseline comparison demonstrates that the model did not outperform the simple previous-close strategy.

Potential improvements include:

* Test nonlinear machine-learning models such as Random Forest and Gradient Boosting.
* Add additional technical indicators.
* Include market-wide and sector-level features.
* Add volatility-regime information.
* Investigate feature importance and multicollinearity.
* Use walk-forward or rolling-window validation.
* Evaluate directional accuracy in addition to price-error metrics.
* Compare against stronger financial forecasting baselines.
* Explore time-series models such as ARIMA or other forecasting approaches.
* Include macroeconomic and market-sentiment variables where appropriate.

These improvements could provide a more robust evaluation of predictive performance.

# Complete Project Workflow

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
Predictive Feature Engineering
       ↓
Chronological Train-Test Split
       ↓
Linear Regression Modeling
       ↓
Performance Evaluation
       ↓
Baseline Comparison
       ↓
Residual Analysis
       ↓
Final Validation
       ↓
Financial Forecasting Insights
```

# Project Progress

| Week   | Task                                         | Status      |
| ------ | -------------------------------------------- | ----------- |
| Week 1 | Project Planning & Data Acquisition Plan     | ✅ Completed |
| Week 2 | Data Wrangling & Processing                  | ✅ Completed |
| Week 3 | EDA & Visualization                          | ✅ Completed |
| Week 4 | Predictive Modeling & Performance Evaluation | ✅ Completed |

**Current milestone: 4/4 weeks completed. 🎉🚀**

The YUVA Intern Financial Market Analysis project has completed its planned four-week workflow, progressing from project planning and data acquisition through data processing, exploratory analysis, visualization, predictive modeling, model evaluation, baseline comparison, residual analysis, and final technical validation.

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
    ├── outlier_summary.csv
    └── week4_predictions.csv

notebooks/
└── .gitkeep

reports/
├── YuvaIntern_Week1_Financial_Market_Analysis_Project_Plan.docx
├── YuvaIntern_Week2_Data_Wrangling_and_Processing_Report.docx
├── YuvaIntern_Week3_Exploratory_Data_Analysis_Report.docx
└── YuvaIntern_Week4_Predictive_Modeling_and_Performance_Evaluation_Report.docx

src/
├── data_acquisition.py
├── initial_assessment.py
├── data_cleaning.py
├── outlier_detection.py
├── add_outlier_flags.py
├── data_structuring.py
├── final_validation.py
├── eda_analysis.py
├── visualizations.py
├── week4_data_preparation.py
├── week4_feature_engineering.py
├── week4_data_split.py
├── week4_model_training.py
├── week4_model_evaluation.py
├── week4_model_analysis.py
├── week4_visualizations.py
└── week4_final_validation.py

visualizations/
├── average_daily_return_by_instrument.png
├── average_trading_volume_by_instrument.png
├── average_volatility_by_instrument.png
├── closing_price_trends.png
├── correlation_heatmap.png
├── daily_return_distribution.png
├── extreme_daily_returns.png
├── outliers_by_instrument.png
└── week4/
    ├── actual_vs_predicted.png
    ├── residuals_over_time.png
    ├── residual_distribution.png
    └── actual_vs_predicted_scatter.png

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
* scikit-learn
* yfinance
* Git
* GitHub
* Microsoft Word / DOCX

# Complete Data Analysis & Predictive Modeling Workflow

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
Predictive Feature Engineering
       ↓
Chronological Train-Test Split
       ↓
Linear Regression Modeling
       ↓
Performance Evaluation
       ↓
Baseline Comparison
       ↓
Residual Analysis
       ↓
Final Validation
       ↓
Financial Forecasting Insights
```

# Source Code

## Data Acquisition

`src/data_acquisition.py`

Downloads historical financial-market data using `yfinance`.

## Data Assessment

`src/initial_assessment.py`

Profiles the raw datasets and reports schema, data types, missing values, duplicates, and sample records.

## Data Cleaning

`src/data_cleaning.py`

Cleans raw financial datasets and performs financial feature engineering.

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

## Week 4 Data Preparation

`src/week4_data_preparation.py`

Loads and validates the NIFTY 50 dataset required for predictive modeling.

## Week 4 Feature Engineering

`src/week4_feature_engineering.py`

Creates lag-based and technical features and generates the `Next_Close` prediction target.

## Week 4 Data Splitting

`src/week4_data_split.py`

Performs the chronological 80/20 train-test split without shuffling.

## Week 4 Model Training

`src/week4_model_training.py`

Trains the Linear Regression model using the selected financial features.

## Week 4 Model Evaluation

`src/week4_model_evaluation.py`

Calculates MAE, MSE, RMSE, R², and MAPE.

## Week 4 Model Analysis

`src/week4_model_analysis.py`

Compares the Linear Regression model with the previous-close baseline and performs residual and prediction-error analysis.

## Week 4 Visualizations

`src/week4_visualizations.py`

Generates four model-performance visualizations:

* Actual vs Predicted
* Residuals Over Time
* Residual Distribution
* Actual vs Predicted Scatter

## Week 4 Final Validation

`src/week4_final_validation.py`

Performs final technical validation of the Week 4 dataset, prediction file, model metrics, and visualization outputs.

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

From the repository root, run the data-processing workflow:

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

Generate Week 3 visualizations:

```bash
python src/visualizations.py
```

Run the Week 4 predictive-modeling workflow:

```bash
python src/week4_data_preparation.py
python src/week4_feature_engineering.py
python src/week4_data_split.py
python src/week4_model_training.py
python src/week4_model_evaluation.py
python src/week4_model_analysis.py
python src/week4_visualizations.py
python src/week4_final_validation.py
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

Combined financial-market dataset containing **13,625 observations and 17 columns**.

## Week 4 Prediction Results

`data/processed/week4_predictions.csv`

Contains the actual and predicted next-trading-day NIFTY 50 closing prices for the **237 test observations**.

## Week 3 Report

`reports/YuvaIntern_Week3_Exploratory_Data_Analysis_Report.docx`

Contains detailed EDA, statistical analysis, hypothesis validation, and visualization results.

## Week 4 Report

`reports/YuvaIntern_Week4_Predictive_Modeling_and_Performance_Evaluation_Report.docx`

Contains the predictive-modeling methodology, data-splitting strategy, model development, performance metrics, baseline comparison, residual analysis, limitations, and conclusions.

# Week 4 Predictive Modeling Summary

The Week 4 stage used NIFTY 50 historical market data to predict the **next trading day's closing price**.

### Modeling Dataset

* Original NIFTY 50 observations: **1,235**
* Modeling observations: **1,185**
* Modeling columns: **13**
* Missing values: **0**
* Duplicate rows: **0**
* Modeling period: **2021-10-27 to 2026-08-13**

### Predictive Features

The Linear Regression model used 11 features:

* Open
* High
* Low
* Volume
* Daily_Return
* MA_20
* MA_50
* Rolling_Volatility_20D
* Close_Lag_1
* Close_Lag_5
* Close_Lag_10

### Target

`Next_Close`

Represents the closing price of the next trading day.

### Train-Test Split

A chronological 80/20 split was used without shuffling.

* Training observations: **948**
* Testing observations: **237**
* Training period: **2021-10-27 to 2025-08-26**
* Testing period: **2025-08-28 to 2026-08-13**

# Week 4 Model Performance

| Metric | Linear Regression | Previous-Close Baseline |
| ------ | ----------------: | ----------------------: |
| MAE    |          161.3618 |                149.7240 |
| MSE    |       47,994.0802 |             40,926.3104 |
| RMSE   |          219.0755 |                202.3025 |
| R²     |            0.9492 |                  0.9567 |

Additional model analysis:

* Actual vs predicted correlation: **0.9743**
* Predictions within ±1%: **79.32%**
* Predictions within ±2%: **96.62%**
* Mean residual: **-10.6508**
* Median residual: **4.3931**
* Residual standard deviation: **219.2796**

### Key Evaluation Finding

Although the Linear Regression model achieved strong predictive performance, it **did not outperform the simple previous-close baseline**.

The baseline achieved lower MAE, MSE, and RMSE and a higher R² score.

This demonstrates the importance of comparing machine-learning models against appropriate benchmark strategies rather than evaluating model performance using absolute metrics alone.

# Week 4 Validation

The final validation successfully confirmed:

* Required processed dataset available
* Prediction file available
* Four Week 4 visualizations available
* 1,185 modeling observations
* 13 modeling columns
* Zero missing values
* Zero duplicate rows
* 948 training observations
* 237 testing observations
* Chronological 80/20 split
* No data shuffling
* 11 predictive features
* `Next_Close` target
* 237 prediction rows
* Zero missing prediction values
* Linear Regression metrics successfully generated

**Final Validation Status: PASS ✅**

# Notes About Raw and Processed Data

* `data/raw/` contains source CSV files downloaded by the acquisition script.
* `data/processed/` contains outputs generated by the processing and modeling workflows.
* The CSV files are intentionally tracked because they are part of the internship deliverable.
* Week 3 visualizations are tracked as project outputs.
* Week 4 model-performance visualizations are stored under `visualizations/week4/`.
* Derived financial features such as moving averages and rolling volatility naturally contain initial missing values due to their calculation windows.
* The Week 4 modeling dataset removes unavailable warm-up observations before training.
* The predictive modeling stage uses a chronological split to avoid inappropriate future-information leakage.

# Future Improvements

Potential future extensions include:

* Test nonlinear models such as Random Forest and Gradient Boosting.
* Add additional technical indicators.
* Include market-wide and sector-level features.
* Add volatility-regime information.
* Investigate feature importance and multicollinearity.
* Use walk-forward or rolling-window validation.
* Evaluate directional accuracy in addition to price-error metrics.
* Compare against stronger financial forecasting baselines.
* Explore time-series models such as ARIMA and other forecasting approaches.
* Include macroeconomic and market-sentiment variables where appropriate.
* Build interactive financial analytics dashboards using Power BI or Plotly.
* Add automated unit and data-quality tests.
* Parameterize tickers, date ranges, and output paths through configuration.
* Add automated report generation.
* Improve reproducibility using a locked Python environment.

# Attribution

**YUVA Intern — Financial Market Analysis**

Completed internship tasks:

* Week 1 — Project Planning and Data Acquisition Plan
* Week 2 — Data Wrangling and Processing
* Week 3 — Exploratory Data Analysis and Visualization
* Week 4 — Predictive Modeling and Performance Evaluation

Historical market data is obtained through the `yfinance` Python package using the acquisition workflow implemented in this repository.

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

# Final Project Progress

| Week   | Task                                         | Status      |
| ------ | -------------------------------------------- | ----------- |
| Week 1 | Project Planning & Data Acquisition Plan     | ✅ Completed |
| Week 2 | Data Wrangling & Processing                  | ✅ Completed |
| Week 3 | EDA & Visualization                          | ✅ Completed |
| Week 4 | Predictive Modeling & Performance Evaluation | ✅ Completed |

**Current milestone: 4/4 weeks completed. 🎉🚀**

The complete YUVA Intern Financial Market Analysis project is now finished, covering the full workflow from **financial data acquisition and processing to EDA, statistical analysis, visualization, predictive modeling, performance evaluation, baseline comparison, residual analysis, and final validation.**
