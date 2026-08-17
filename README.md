# Financial Market Analysis: Data Wrangling and Processing

## Project overview

This repository contains the ongoing Week 2 work for the YUVA Intern Financial Market Analysis project. It prepares historical market-price data for analysis by assessing raw files, cleaning and enriching each instrument dataset, detecting and flagging return outliers, combining the results, and validating the combined dataset.

**Project Status:** 🟡 In Progress

## YUVA Internship context

This work is being developed as part of the **YUVA Intern** programme. Week 2 focuses on **Financial Market Analysis – Data Wrangling and Processing**.

## Week 1: Project Planning and Data Acquisition Plan

Week 1 established the foundation for the Financial Market Analysis project before implementation began. The planning phase defined the analysis objectives, identified suitable financial data sources, selected the financial instruments and required market fields, and outlined the complete data-processing workflow.

### Week 1 objectives

- Define the overall scope of the Financial Market Analysis project.
- Identify reliable sources for historical financial-market data.
- Evaluate possible data sources such as APIs, publicly available datasets, and financial-data platforms.
- Select NIFTY 50 and a set of NSE-listed companies for analysis.
- Define required market fields: Date, Open, High, Low, Close, Adjusted Close, Volume, Company, and Ticker.
- Plan the data acquisition, cleaning, transformation, validation, and analysis workflow.
- Establish a structured project directory for raw data, processed data, source code, reports, notebooks, and visualizations.
- Document the planned methodology before beginning the data-wrangling stage.

### Planned data sources

The Week 1 planning phase considered publicly available financial-data sources and APIs suitable for historical market-price data. The project ultimately uses the `yfinance` Python package for historical market-data acquisition.

### Selected instruments

- NIFTY 50
- Bharti Airtel
- HDFC Bank
- ITC
- Larsen & Toubro
- Maruti Suzuki
- NTPC
- Reliance Industries
- Sun Pharma
- TCS
- Titan Company

### Planned workflow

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
Exploratory Analysis & Visualization
```

## Week 2 objective

Create analysis-ready financial-market datasets from the collected raw data while preserving data quality, documenting transformations, and validating the combined output.

## Current Progress

### Completed

- Data acquisition for NIFTY 50 and ten selected NSE-listed companies; 11 raw CSV files are present.
- Initial assessment implementation for schema, data types, missing values, duplicates, and sample records.
- Data cleaning and financial-consistency checks, with 11 processed instrument CSV files present.
- Feature engineering for daily returns, moving averages, rolling volatility, and normalized prices.
- Missing-value assessment for source and derived data fields.
- Outlier detection using IQR and Z-score methods, with `outlier_summary.csv` present.
- Row-level outlier flagging using `IQR_Outlier`, `ZScore_Outlier`, and `Outlier_Status`.
- Data structuring, with `financial_market_combined.csv` present.
- Final validation implementation for the combined dataset.

### In Progress

- Exploratory notebook work; the `notebooks/` directory is currently reserved and contains no notebooks.
- Visualizations; the `visualizations/` directory is currently reserved and contains no chart or figure files.
- Further analysis and interpretation using the validated combined dataset.

## Dataset description

The repository includes 11 raw and 11 corresponding processed CSV files for the following instruments:

- NIFTY50
- Bharti Airtel
- HDFC Bank
- ITC
- Larsen & Toubro
- Maruti Suzuki
- NTPC
- Reliance Industries
- Sun Pharma
- TCS
- Titan Company

Raw files contain historical OHLCV data with `Date`, `Adj Close`, `Close`, `High`, `Low`, `Open`, `Volume`, `Company`, and `Ticker`. Processed files add derived fields and outlier flags. Each processed instrument file contains approximately 1,235–1,239 rows. The combined processed dataset contains 13,625 rows spanning 16 August 2021 to 14 August 2026.

This is a data-preparation project, so there is no model target variable. `Date` and `Company` act as the record-level business key checked during final validation.

## Project structure

```text
data/
├── raw/                       # Original instrument-level CSV files
└── processed/                 # Cleaned, enriched, combined, and summary CSV files
notebooks/                     # Reserved for exploratory notebooks
reports/                       # Internship project-plan and Week 2 report documents
src/
├── data_acquisition.py        # Downloads raw market data
├── initial_assessment.py      # Profiles raw CSV files
├── data_cleaning.py           # Cleans and enriches each dataset
├── outlier_detection.py       # Creates instrument-level outlier summary
├── add_outlier_flags.py       # Adds row-level IQR/Z-score flags
├── data_structuring.py        # Combines processed datasets
└── final_validation.py        # Validates the combined dataset
visualizations/                # Reserved for charts and figures
```

## Technologies and libraries

- Python
- pandas
- NumPy
- yfinance

## Data-processing workflow

1. `data_acquisition.py` downloads each configured ticker to `data/raw/`.
2. `initial_assessment.py` reports basic quality and schema information for raw CSV files.
3. `data_cleaning.py` writes enriched instrument files to `data/processed/`.
4. `outlier_detection.py` creates `outlier_summary.csv` from daily returns.
5. `add_outlier_flags.py` adds row-level outlier columns to every `*_processed.csv` file.
6. `data_structuring.py` concatenates processed instrument files into `financial_market_combined.csv`.
7. `final_validation.py` checks the combined dataset.

## Data cleaning and feature engineering

For each raw file, the cleaning script:

- Converts `Date` to datetime with invalid values coerced to missing, then drops invalid-date rows.
- Removes fully duplicated rows when found.
- Sorts data by date.
- Checks `High`/`Low`/`Open`/`Close` relationships and negative volume, reporting any violations.
- Creates `Daily_Return` from percentage changes in `Adj Close`.
- Creates 20-day and 50-day moving averages (`MA_20`, `MA_50`).
- Creates 20-day rolling standard deviation of daily returns (`Rolling_Volatility_20D`).
- Creates `Normalized_Price`, with the first adjusted-close price rebased to 100 when that initial price is non-zero.

## Missing-value handling

The implementation removes rows only when their date cannot be parsed. It does not impute financial values. In the processed datasets, the first `Daily_Return` value and the initial windows for moving-average and rolling-volatility features remain missing by design. The combined dataset has 11 missing `Daily_Return` values, 209 missing `MA_20` values, 539 missing `MA_50` values, and 220 missing `Rolling_Volatility_20D` values, corresponding to these calculated-feature warm-up periods.

## Outlier detection and flagging

Outliers are assessed on `Daily_Return` for each instrument using:

- **IQR method:** values below `Q1 - 1.5 × IQR` or above `Q3 + 1.5 × IQR`.
- **Z-score method:** absolute z-score greater than 3, when the return standard deviation is non-zero.

`outlier_detection.py` records per-instrument thresholds, counts, and extreme-return dates in `data/processed/outlier_summary.csv`. `add_outlier_flags.py` adds `IQR_Outlier`, `ZScore_Outlier`, and `Outlier_Status` fields to every processed instrument dataset. `Outlier_Status` is classified as `Both Methods`, `IQR Only`, `Z-Score Only`, or `Normal`.

## Validation steps

`final_validation.py` checks:

- Dataset dimensions and unique companies/tickers.
- Date parsing and date range.
- Missing values by column.
- Fully duplicated rows and duplicate `Date` + `Company` records.
- Numeric coercion validity for price, volume, and derived numerical fields.
- OHLC consistency, negative volume, and non-positive closing prices.
- Outlier-status distribution and records per instrument.

## Output files

- `data/processed/<instrument>_processed.csv` — cleaned, enriched, and flagged instrument datasets.
- `data/processed/outlier_summary.csv` — per-instrument IQR/Z-score outlier summary.
- `data/processed/financial_market_combined.csv` — chronologically sorted combined dataset with 17 columns.

## How to run

Create and activate a virtual environment, then install the project dependencies:

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

From the repository root, run the scripts in workflow order:

```bash
python src/data_acquisition.py
python src/initial_assessment.py
python src/data_cleaning.py
python src/outlier_detection.py
python src/add_outlier_flags.py
python src/data_structuring.py
python src/final_validation.py
```

## Notes about raw and processed data

- `data/raw/` contains source CSV files downloaded by the acquisition script.
- `data/processed/` contains outputs produced by the processing scripts. The flagging, structuring, and acquisition scripts write to their named output locations when run.
- The CSV files are intentionally tracked: they are part of this internship deliverable and are not excluded by `.gitignore`.

## Future improvements

- Add automated tests for schema, row-count, and transformation checks.
- Parameterize the date range, tickers, and output paths through configuration.
- Add a reproducible environment lock file after confirming the intended Python version.
- Add notebooks and visualizations that consume the validated combined dataset.

## Attribution

**YUVA Intern — Week 2: Financial Market Analysis – Data Wrangling and Processing**

Prepared as ongoing internship project work. Historical market data is obtained through the `yfinance` package by the acquisition script.

## Author

**SIDDIQUE H**

BCA Student | Data Analytics Enthusiast

- Focus Areas: Data Analytics, Python, SQL, Excel, Power BI
