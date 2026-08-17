import os
import pandas as pd
import numpy as np

PROCESSED_DATA_DIR = "data/processed"

print("=" * 70)
print("YUVA INTERN - OUTLIER FLAGGING")
print("=" * 70)

files = [
    file for file in os.listdir(PROCESSED_DATA_DIR)
    if file.endswith("_processed.csv")
]

for file in sorted(files):

    file_path = os.path.join(PROCESSED_DATA_DIR, file)
    df = pd.read_csv(file_path)

    returns = df["Daily_Return"]

    # IQR calculation
    Q1 = returns.quantile(0.25)
    Q3 = returns.quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    df["IQR_Outlier"] = (
        (returns < lower_bound) |
        (returns > upper_bound)
    )

    # Z-score calculation
    mean_return = returns.mean()
    std_return = returns.std()

    if std_return != 0:
        z_score = (returns - mean_return) / std_return
        df["ZScore_Outlier"] = z_score.abs() > 3
    else:
        df["ZScore_Outlier"] = False

    # Combined classification
    df["Outlier_Status"] = np.select(
        [
            df["IQR_Outlier"] & df["ZScore_Outlier"],
            df["IQR_Outlier"],
            df["ZScore_Outlier"]
        ],
        [
            "Both Methods",
            "IQR Only",
            "Z-Score Only"
        ],
        default="Normal"
    )

    # Save updated processed dataset
    df.to_csv(file_path, index=False)

    print(
        f"{df['Company'].iloc[0]}: "
        f"{(df['Outlier_Status'] != 'Normal').sum()} "
        f"flagged observations"
    )

print("\n" + "=" * 70)
print("OUTLIER FLAGGING COMPLETED")
print("=" * 70)