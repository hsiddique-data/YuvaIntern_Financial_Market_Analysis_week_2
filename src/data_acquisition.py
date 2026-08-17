import os
import pandas as pd
import yfinance as yf

# ---------------------------------------------------------
# Project: Yuva Intern - Financial Market Analysis
# Purpose: Download historical financial market data
# ---------------------------------------------------------

# Date range planned in Week 1
START_DATE = "2021-08-15"
END_DATE = "2026-08-16"

# NIFTY 50 + 10 companies selected in Week 1
TICKERS = {
    "NIFTY50": "^NSEI",
    "Reliance Industries": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "Maruti Suzuki": "MARUTI.NS",
    "Sun Pharma": "SUNPHARMA.NS",
    "ITC": "ITC.NS",
    "Larsen & Toubro": "LT.NS",
    "Bharti Airtel": "BHARTIARTL.NS",
    "NTPC": "NTPC.NS",
    "Titan Company": "TITAN.NS"
}

# Project directories
RAW_DATA_DIR = "data/raw"

# Create raw-data directory if it does not exist
os.makedirs(RAW_DATA_DIR, exist_ok=True)

print("=" * 60)
print("YUVA INTERN - FINANCIAL MARKET DATA ACQUISITION")
print("=" * 60)

print(f"\nPeriod: {START_DATE} to {END_DATE}")
print(f"Number of instruments: {len(TICKERS)}")

# ---------------------------------------------------------
# Download each instrument separately
# ---------------------------------------------------------

for company_name, ticker in TICKERS.items():

    print(f"\nDownloading: {company_name} ({ticker})")

    try:
        data = yf.download(
            ticker,
            start=START_DATE,
            end=END_DATE,
            auto_adjust=False,
            progress=False
        )

        if data.empty:
            print("WARNING: No data returned.")
            continue

        # Flatten columns if yfinance returns MultiIndex columns
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)

        # Reset index so Date becomes a normal column
        data.reset_index(inplace=True)

        # Add company/ticker information
        data["Company"] = company_name
        data["Ticker"] = ticker

        # Save raw data
        safe_name = company_name.replace(" ", "_")
        file_path = os.path.join(
            RAW_DATA_DIR,
            f"{safe_name}_raw.csv"
        )

        data.to_csv(file_path, index=False)

        print(f"Saved: {file_path}")
        print(f"Rows: {len(data)}")
        print(f"Columns: {len(data.columns)}")

    except Exception as error:
        print(f"ERROR downloading {company_name}: {error}")

print("\n" + "=" * 60)
print("DATA ACQUISITION COMPLETED")
print("=" * 60)