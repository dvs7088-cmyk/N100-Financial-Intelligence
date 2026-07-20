"""
Sprint 2 - Day 11
Cash Flow KPIs & Capital Allocation
"""


def calculate_free_cash_flow(operating_activity, investing_activity):
    """
    Free Cash Flow = Operating Activity + Investing Activity
    Negative value is allowed
    """
    return operating_activity + investing_activity


def calculate_cfo_quality_score(cfo_values, pat_values):
    """
    CFO Quality Score = Average(CFO / PAT) over available years

    > 1.0       High Quality
    0.5 - 1.0   Moderate
    < 0.5       Accrual Risk
    """

    if not cfo_values or not pat_values:
        return None, "NO_DATA"

    ratios = []

    for cfo, pat in zip(cfo_values, pat_values):

        if pat == 0:
            return None, "ZERO_PAT"

        ratios.append(cfo / pat)

    score = sum(ratios) / len(ratios)

    if score > 1:
        category = "High Quality"

    elif score >= 0.5:
        category = "Moderate"

    else:
        category = "Accrual Risk"

    return round(score, 2), category


def calculate_capex_intensity(investing_activity, sales):
    """
    CapEx Intensity = abs(Investing Activity) / Sales * 100

    <3%      Asset Light
    3-8%     Moderate
    >8%      Capital Intensive
    """

    if sales == 0:
        return None, "ZERO_SALES"

    intensity = (abs(investing_activity) / sales) * 100

    if intensity < 3:
        category = "Asset Light"

    elif intensity <= 8:
        category = "Moderate"

    else:
        category = "Capital Intensive"

    return round(intensity, 2), category


def calculate_fcf_conversion_rate(fcf, operating_profit):
    """
    FCF Conversion Rate = FCF / Operating Profit * 100
    """

    if operating_profit == 0:
        return None

    return round((fcf / operating_profit) * 100, 2)


def classify_capital_allocation(cfo, cfi, cff, cfo_pat_ratio=None):
    """
    Capital Allocation Pattern:

    (+,-,-) = Reinvestor
    (+,-,-) with high CFO/PAT = Shareholder Returns
    (+,+,-) = Liquidating Assets
    (-,+,+) = Distress Signal
    (-,-,+) = Growth Funded by Debt
    (+,+,+) = Cash Accumulator
    (-,-,-) = Pre-Revenue
    (+,-,+) = Mixed
    """

    signs = (
        cfo > 0,
        cfi > 0,
        cff > 0
    )

    if signs == (True, False, False):

        if cfo_pat_ratio and cfo_pat_ratio > 1:
            return "Shareholder Returns"

        return "Reinvestor"

    elif signs == (True, True, False):
        return "Liquidating Assets"

    elif signs == (False, True, True):
        return "Distress Signal"

    elif signs == (False, False, True):
        return "Growth Funded by Debt"

    elif signs == (True, True, True):
        return "Cash Accumulator"

    elif signs == (False, False, False):
        return "Pre-Revenue"

    elif signs == (True, False, True):
        return "Mixed"

    return "Unknown"

if __name__ == "__main__":

    fcf = calculate_free_cash_flow(500, -200)

    print("Free Cash Flow:", fcf)

    print(
        "CFO Quality:",
        calculate_cfo_quality_score(
            [600, 650, 700, 720, 750],
            [500, 550, 600, 620, 650],
        ),
    )

    print(
        "CapEx Intensity:",
        calculate_capex_intensity(-250, 5000),
    )

    print(
        "FCF Conversion:",
        calculate_fcf_conversion_rate(fcf, 800),
    )

    print(
        "Capital Allocation:",
        classify_capital_allocation(
            500,
            -200,
            -100,
            1.2,
        ),
    )