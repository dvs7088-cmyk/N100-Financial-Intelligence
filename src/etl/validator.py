import os
import pandas as pd

RAW_FOLDER = "data/raw"


def validate_file(file_name):
    file_path = os.path.join(RAW_FOLDER, file_name)

    # Files that need header=1
    header_one_files = [
        "analysis.xlsx",
        "balancesheet.xlsx",
        "cashflow.xlsx",
        "companies.xlsx",
        "documents.xlsx",
        "profitandloss.xlsx",
        "prosandcons.xlsx",
    ]

    if file_name in header_one_files:
        df = pd.read_excel(file_path, header=1)
    else:
        df = pd.read_excel(file_path)

    print("-" * 50)
    print("File:", file_name)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    missing_values = df.isnull().sum().sum()
    duplicate_rows = df.duplicated().sum()

    print("Missing Values:", missing_values)
    print("Duplicate Rows:", duplicate_rows)


def validate_all_files():
    files = os.listdir(RAW_FOLDER)

    for file in files:
        if file.endswith(".xlsx"):
            validate_file(file)


if __name__ == "__main__":
    print("Data Validation Report")
    print("=" * 50)
    validate_all_files()