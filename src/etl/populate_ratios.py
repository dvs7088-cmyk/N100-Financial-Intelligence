"""
Sprint 2 - Day 12
Populate financial_ratios Table in SQLite
"""

import sqlite3
import pandas as pd

from src.analytics.ratios import (
    net_profit_margin,
    operating_profit_margin,
    return_on_equity,
    debt_to_equity,
    asset_turnover
)

from src.analytics.cashflow_kpis import (
    calculate_free_cash_flow
)


DB_PATH = "db/nifty100.db"


def create_financial_ratios_table(conn):

    query = """
    CREATE TABLE IF NOT EXISTS financial_ratios (

        company_id TEXT,
        year INTEGER,

        net_profit_margin_pct REAL,
        operating_profit_margin_pct REAL,
        return_on_equity_pct REAL,

        debt_to_equity REAL,
        interest_coverage REAL,
        asset_turnover REAL,

        free_cash_flow_cr REAL,
        capex_cr REAL,

        earnings_per_share REAL,
        book_value_per_share REAL,

        revenue_cagr_5yr REAL,
        pat_cagr_5yr REAL,
        eps_cagr_5yr REAL,

        composite_quality_score REAL
    )
    """

    conn.execute(query)
    conn.commit()


def load_tables(conn):

    profit_loss = pd.read_sql(
        "SELECT * FROM profitandloss",
        conn
    )

    balance_sheet = pd.read_sql(
        "SELECT * FROM balancesheet",
        conn
    )

    cash_flow = pd.read_sql(
        "SELECT * FROM cashflow",
        conn
    )

    return profit_loss, balance_sheet, cash_flow


def calculate_ratios():

    conn = sqlite3.connect(DB_PATH)

    print("Database Path:", DB_PATH)

    print("\nAvailable Tables:")
    print(
        pd.read_sql(
            "SELECT name FROM sqlite_master WHERE type='table'",
            conn
        )
    )


    create_financial_ratios_table(conn)


    profit_loss, balance_sheet, cash_flow = load_tables(conn)


    print("\nProfit Loss Shape:", profit_loss.shape)
    print("Balance Sheet Shape:", balance_sheet.shape)
    print("Cash Flow Shape:", cash_flow.shape)


    results = []


    for _, row in profit_loss.iterrows():

        company_id = row.get(
            "company_id",
            None
        )

        year = row.get(
            "year",
            None
        )


        sales = row.get(
            "sales",
            0
        )

        net_profit = row.get(
            "net_profit",
            0
        )


        npm = net_profit_margin(
            net_profit,
            sales
        )


        results.append({

            "company_id": company_id,

            "year": year,

            "net_profit_margin_pct": npm,

            "operating_profit_margin_pct": None,

            "return_on_equity_pct": None,

            "debt_to_equity": None,

            "interest_coverage": None,

            "asset_turnover": None,

            "free_cash_flow_cr": None,

            "capex_cr": None,

            "earnings_per_share": None,

            "book_value_per_share": None,

            "revenue_cagr_5yr": None,

            "pat_cagr_5yr": None,

            "eps_cagr_5yr": None,

            "composite_quality_score": None
        })


    ratio_df = pd.DataFrame(results)


    ratio_df.to_sql(
        "financial_ratios",
        conn,
        if_exists="replace",
        index=False
    )


    count = pd.read_sql(
        "SELECT COUNT(*) as total_rows FROM financial_ratios",
        conn
    )

    print("\nFinancial Ratios Count:")
    print(count)


    conn.close()



if __name__ == "__main__":

    calculate_ratios()
