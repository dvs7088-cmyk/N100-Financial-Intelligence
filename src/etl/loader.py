import os
import pandas as pd

RAW_FOLDER = "data/raw"

# Files that contain an extra title row
header_one_files = [
    "analysis.xlsx",
    "balancesheet.xlsx",
    "cashflow.xlsx",
    "companies.xlsx",
    "documents.xlsx",
    "profitandloss.xlsx",
    "prosandcons.xlsx"
]


def load_excel(file_name):
    file_path = os.path.join(RAW_FOLDER, file_name)

    if not os.path.exists(file_path):
        print(f"{file_name} not found")
        return

    # Choose the correct header row
    if file_name in header_one_files:
        df = pd.read_excel(file_path, header=1)
    else:
        df = pd.read_excel(file_path)

    print("-" * 50)
    print("File:", file_name)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Column Names:")
    print(df.columns.tolist())

    print("\nFirst 5 Rows:")
    print(df.head())


def load_all_files():
    files = os.listdir(RAW_FOLDER)

    for file in files:
        if file.endswith(".xlsx"):
            load_excel(file)


if __name__ == "__main__":
    load_all_files()
    