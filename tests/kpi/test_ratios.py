"""
Sprint 2 - Financial Ratio Functions
Day 08 + Day 09
"""


# ==========================================
# DAY 08 - PROFITABILITY RATIOS
# ==========================================

def net_profit_margin(net_profit, sales):
    """Net Profit Margin (%)"""
    if sales == 0:
        return None
    return round((net_profit / sales) * 100, 2)


def operating_profit_margin(operating_profit, sales):
    """Operating Profit Margin (%)"""
    if sales == 0:
        return None
    return round((operating_profit / sales) * 100, 2)


def return_on_equity(net_profit, equity_capital, reserves):
    """Return on Equity (%)"""
    total_equity = equity_capital + reserves

    if total_equity <= 0:
        return None

    return round((net_profit / total_equity) * 100, 2)


def return_on_capital_employed(ebit, equity_capital, reserves, borrowings):
    """Return on Capital Employed (%)"""
    capital_employed = equity_capital + reserves + borrowings

    if capital_employed <= 0:
        return None

    return round((ebit / capital_employed) * 100, 2)


def return_on_assets(net_profit, total_assets):
    """Return on Assets (%)"""
    if total_assets == 0:
        return None

    return round((net_profit / total_assets) * 100, 2)


# ==========================================
# DAY 09 - LEVERAGE & EFFICIENCY RATIOS
# ==========================================

def debt_to_equity(borrowings, equity_capital, reserves):
    """Debt to Equity Ratio"""

    total_equity = equity_capital + reserves

    if borrowings == 0:
        return 0.0

    if total_equity <= 0:
        return None

    return round(borrowings / total_equity, 2)


def high_leverage_flag(de_ratio, broad_sector):
    """Returns True if leverage is high"""

    if de_ratio is None:
        return False

    return de_ratio > 5 and broad_sector.lower() != "financials"


def interest_coverage_ratio(operating_profit, other_income, interest):
    """Interest Coverage Ratio"""

    if interest == 0:
        return None

    return round((operating_profit + other_income) / interest, 2)


def icr_label(interest):
    """Debt Free Label"""

    if interest == 0:
        return "Debt Free"

    return ""


def icr_warning_flag(icr):
    """ICR Warning"""

    if icr is None:
        return False

    return icr < 1.5


def net_debt(borrowings, investments):
    """Net Debt"""

    return borrowings - investments


def asset_turnover(sales, total_assets):
    """Asset Turnover"""

    if total_assets == 0:
        return None

    return round(sales / total_assets, 2)


# ==========================================
# SAMPLE TESTING
# ==========================================

if __name__ == "__main__":

    print("Net Profit Margin :", net_profit_margin(200, 1000))
    print("Operating Profit Margin :", operating_profit_margin(250, 1000))
    print("ROE :", return_on_equity(300, 100, 900))
    print("ROCE :", return_on_capital_employed(350, 100, 900, 500))
    print("ROA :", return_on_assets(300, 2000))

    print("Debt to Equity :", debt_to_equity(500, 200, 300))
    print("High Leverage :", high_leverage_flag(6.0, "Technology"))
    print("Interest Coverage :", interest_coverage_ratio(400, 100, 100))
    print("ICR Label :", icr_label(0))
    print("ICR Warning :", icr_warning_flag(1.2))
    print("Net Debt :", net_debt(800, 300))
    print("Asset Turnover :", asset_turnover(1000, 500))