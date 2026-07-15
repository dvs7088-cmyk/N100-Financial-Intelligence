import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("db/nifty100.db")

# List of tables
tables = [
    "analysis",
    "balancesheet",
    "cashflow",
    "companies",
    "documents",
    "financial_ratios",
    "market_cap",
    "peer_groups",
    "profitandloss",
    "prosandcons",
    "sectors",
    "stock_prices"
]

print("Database Verification")
print("-" * 40)

for table in tables:
    query = f"SELECT COUNT(*) AS total_rows FROM {table}"
    count = pd.read_sql(query, conn)

    print(f"{table:<20} {count['total_rows'][0]} rows")

conn.close()

print("\nDatabase verification completed successfully!")
