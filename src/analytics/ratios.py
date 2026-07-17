"""
Sprint 2 - Day 08
Financial Ratio Functions
"""

def net_profit_margin(net_profit, sales):
    """
    Net Profit Margin = (Net Profit / Sales) * 100
    """
    if sales == 0:
        return None

    return round((net_profit / sales) * 100, 2)


def operating_profit_margin(operating_profit, sales):
    """
    Operating Profit Margin = (Operating Profit / Sales) * 100
    """
    if sales == 0:
        return None

    return round((operating_profit / sales) * 100, 2)


def return_on_equity(net_profit, equity_capital, reserves):
    """
    ROE = Net Profit / (Equity + Reserves) * 100
    """
    total_equity = equity_capital + reserves

    if total_equity <= 0:
        return None

    return round((net_profit / total_equity) * 100, 2)


def return_on_capital_employed(ebit, equity_capital, reserves, borrowings):
    """
    ROCE = EBIT / (Equity + Reserves + Borrowings) * 100
    """
    capital_employed = equity_capital + reserves + borrowings

    if capital_employed <= 0:
        return None

    return round((ebit / capital_employed) * 100, 2)


def return_on_assets(net_profit, total_assets):
    """
    ROA = Net Profit / Total Assets * 100
    """
    if total_assets == 0:
        return None

    return round((net_profit / total_assets) * 100, 2)


# Sample Testing
if __name__ == "__main__":

    print("Net Profit Margin :", net_profit_margin(200, 1000))
    print("Operating Profit Margin :", operating_profit_margin(250, 1000))
    print("ROE :", return_on_equity(300, 100, 900))
    print("ROCE :", return_on_capital_employed(350, 100, 900, 500))
    print("ROA :", return_on_assets(300, 2000))
    