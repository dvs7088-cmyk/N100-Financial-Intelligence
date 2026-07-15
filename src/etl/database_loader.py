import os
import sqlite3
import pandas as pd

# Folder containing Excel files
RAW_FOLDER = "data/raw"

# Database file
DB_FILE = "db/nifty100.db"

# Output file
OUTPUT_FILE = "output/load_audit.csv"

# Create database connection
conn = sqlite3.connect(DB_FILE)

# Store audit information
audit = []

# Get all Excel files
files = os.listdir(RAW_FOLDER)

for file in files:

    if file.endswith(".xlsx"):

        file_path = os.path.join(RAW_FOLDER, file)

        # Some files have headers in the second row
        if file in [
            "analysis.xlsx",
            "balancesheet.xlsx",
            "cashflow.xlsx",
            "companies.xlsx",
            "documents.xlsx",
            "profitandloss.xlsx",
            "prosandcons.xlsx"
        ]:
            df = pd.read_excel(file_path, header=1)
        else:
            df = pd.read_excel(file_path)

        # Table name = file name without .xlsx
        table_name = file.replace(".xlsx", "")

        # Save data into SQLite database
        df.to_sql(table_name, conn, if_exists="replace", index=False)

        print(f"{table_name} table created")

        # Save audit information
        audit.append({
            "Table": table_name,
            "Rows Loaded": len(df),
            "Rejected Rows": 0
        })

# Close database
conn.close()

# Create load audit CSV
audit_df = pd.DataFrame(audit)
audit_df.to_csv(OUTPUT_FILE, index=False)

print("\nDatabase created successfully!")
print("Load Audit Created Successfully!")