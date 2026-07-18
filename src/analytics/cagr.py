"""
Sprint 2 - Day 10
CAGR Engine
"""


def calculate_cagr(start_value, end_value, years):
    """
    Calculate CAGR
    Formula:
    CAGR = ((End Value / Start Value) ** (1 / Years) - 1) * 100
    """

    if years <= 0:
        return None, "INVALID_YEARS"
    
    if years is None:
        return None, "INSUFFICIENT"

    if start_value == 0:
        return None, "ZERO_BASE"

    if start_value > 0 and end_value > 0:
        cagr = ((end_value / start_value) ** (1 / years) - 1) * 100
        return round(cagr, 2), None

    if start_value > 0 and end_value < 0:
        return None, "DECLINE_TO_LOSS"

    if start_value < 0 and end_value > 0:
        return None, "TURNAROUND"

    if start_value < 0 and end_value < 0:
        return None, "BOTH_NEGATIVE"

    return None, "UNKNOWN"


def revenue_cagr(start_revenue, end_revenue, years):
    return calculate_cagr(start_revenue, end_revenue, years)


def pat_cagr(start_pat, end_pat, years):
    return calculate_cagr(start_pat, end_pat, years)


def eps_cagr(start_eps, end_eps, years):
    return calculate_cagr(start_eps, end_eps, years)


if __name__ == "__main__":

    print("Revenue CAGR :", revenue_cagr(100, 150, 5))
    print("PAT CAGR :", pat_cagr(50, 80, 5))
    print("EPS CAGR :", eps_cagr(10, 20, 5))