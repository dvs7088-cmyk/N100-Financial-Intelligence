"""
Sprint 2 - Day 12
Financial Ratio Engine
Populate financial_ratios table
"""

import os

LOG_FILE = "output/ratio_edge_cases.log"


def log_ratio_edge_case(
    company_id,
    year,
    ratio_name,
    source_value,
    computed_value,
    category,
):
    """
    Log ratio anomalies to output/ratio_edge_cases.log
    """

    os.makedirs("output", exist_ok=True)

    with open(LOG_FILE, "a", encoding="utf-8") as file:

        file.write("=" * 60 + "\n")
        file.write(f"Company ID : {company_id}\n")
        file.write(f"Year       : {year}\n")
        file.write(f"Ratio      : {ratio_name}\n")
        file.write(f"Source     : {source_value}\n")
        file.write(f"Computed   : {computed_value}\n")
        file.write(f"Category   : {category}\n")
        file.write("=" * 60 + "\n\n")

import sqlite3
import pandas as pd


DB_PATH = "db/nifty100.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


# ---------------- KPI Functions ----------------


def net_profit_margin(net_profit, sales):

    if sales == 0:
        return None

    return round((net_profit / sales) * 100, 2)



def operating_profit_margin(operating_profit, sales):

    if sales == 0:
        return None

    return round((operating_profit / sales) * 100, 2)



def return_on_equity(net_profit, equity):

    if equity <= 0:
        return None

    return round((net_profit / equity) * 100, 2)



def debt_equity(borrowings, equity):

    if borrowings == 0:
        return 0

    if equity <= 0:
        return None

    return round(borrowings / equity, 2)



def interest_coverage(operating_profit, other_income, interest):

    if interest == 0:
        return None

    return round(
        (operating_profit + other_income) / interest,
        2
    )



def asset_turnover(sales, assets):

    if assets == 0:
        return None

    return round(sales / assets, 2)



def free_cash_flow(cfo, cfi):

    return round(cfo + cfi, 2)



# ---------------- Load Data ----------------


def load_data():

    conn = get_connection()

    pnl = pd.read_sql(
        "SELECT * FROM profitandloss",
        conn
    )

    bs = pd.read_sql(
        "SELECT * FROM balancesheet",
        conn
    )

    cf = pd.read_sql(
        "SELECT * FROM cashflow",
        conn
    )

    conn.close()

    return pnl, bs, cf



# ---------------- Engine ----------------


def run_engine():

    print("Loading data...")

    pnl, bs, cf = load_data()


    print("Merging tables...")


    data = pnl.merge(
        bs,
        on=["company_id", "year"],
        how="inner"
    )


    data = data.merge(
        cf,
        on=["company_id", "year"],
        how="inner"
    )


    print("Merged Rows:", len(data))


    output = []


    for _, row in data.iterrows():

        equity = (
            row["equity_capital"]
            +
            row["reserves"]
        )


        output.append({

            "company_id":
                row["company_id"],

            "year":
                row["year"],


            "net_profit_margin_pct":
                net_profit_margin(
                    row["net_profit"],
                    row["sales"]
                ),


            "operating_profit_margin_pct":
                operating_profit_margin(
                    row["operating_profit"],
                    row["sales"]
                ),


            "return_on_equity_pct":
                return_on_equity(
                    row["net_profit"],
                    equity
                ),


            "debt_to_equity":
                debt_equity(
                    row["borrowings"],
                    equity
                ),


            "interest_coverage":
                interest_coverage(
                    row["operating_profit"],
                    row["other_income"],
                    row["interest"]
                ),


            "asset_turnover":
                asset_turnover(
                    row["sales"],
                    row["total_assets"]
                ),


            "free_cash_flow_cr":
                free_cash_flow(
                    row["operating_activity"],
                    row["investing_activity"]
                ),


            "capex_cr":
                abs(row["investing_activity"]),


            "earnings_per_share":
                row["eps"],


            "book_value_per_share":
                None,


            "revenue_cagr_5yr":
                None,


            "pat_cagr_5yr":
                None,


            "eps_cagr_5yr":
                None,


            "composite_quality_score":
                None

        })


    result = pd.DataFrame(output)


    print(
        "Rows to insert:",
        len(result)
    )


    conn = get_connection()


    result.to_sql(
        "financial_ratios",
        conn,
        if_exists="replace",
        index=False
    )


    conn.close()


    print("financial_ratios table updated!")



if __name__ == "__main__":

    run_engine()

    log_ratio_edge_case(
    company_id="TCS",
    year=2025,
    ratio_name="ROE",
    source_value=0.52,
    computed_value=48.91,
    category="Data Source Issue",
)