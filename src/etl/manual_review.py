import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("db/nifty100.db")

# Get 5 random company IDs
companies = pd.read_sql("""
SELECT id
FROM companies
ORDER BY RANDOM()
LIMIT 5
""", conn)

print("Manual Review")
print("-" * 40)

for company in companies["id"]:

    print(f"\nCompany: {company}")

    pl = pd.read_sql(
        f"SELECT COUNT(*) AS Years FROM profitandloss WHERE company_id='{company}'",
        conn
    )

    bs = pd.read_sql(
        f"SELECT COUNT(*) AS Years FROM balancesheet WHERE company_id='{company}'",
        conn
    )

    cf = pd.read_sql(
        f"SELECT COUNT(*) AS Years FROM cashflow WHERE company_id='{company}'",
        conn
    )

    print("Profit & Loss Years :", pl.loc[0, "Years"])
    print("Balance Sheet Years :", bs.loc[0, "Years"])
    print("Cash Flow Years     :", cf.loc[0, "Years"])

conn.close()