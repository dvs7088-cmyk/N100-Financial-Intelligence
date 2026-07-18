"""
Sprint 2 - Day 11
Cash Flow KPI Unit Tests
"""

import unittest

from src.analytics.cashflow_kpis import (
    calculate_free_cash_flow,
    calculate_cfo_quality_score,
    calculate_capex_intensity,
    calculate_fcf_conversion_rate,
    classify_capital_allocation
)


class TestCashFlowKPIs(unittest.TestCase):

    def test_free_cash_flow(self):
        result = calculate_free_cash_flow(500, -200)
        self.assertEqual(result, 300)


    def test_negative_free_cash_flow_allowed(self):
        result = calculate_free_cash_flow(100, -300)
        self.assertEqual(result, -200)


    def test_cfo_quality_high(self):
        score, label = calculate_cfo_quality_score(
            [120, 150, 200],
            [100, 100, 100]
        )

        self.assertEqual(label, "High Quality")


    def test_cfo_quality_zero_pat(self):
        score, label = calculate_cfo_quality_score(
            [100],
            [0]
        )

        self.assertIsNone(score)
        self.assertEqual(label, "ZERO_PAT")


    def test_capex_asset_light(self):
        value, label = calculate_capex_intensity(
            -20,
            1000
        )

        self.assertEqual(label, "Asset Light")


    def test_capex_capital_intensive(self):
        value, label = calculate_capex_intensity(
            -200,
            1000
        )

        self.assertEqual(label, "Capital Intensive")


    def test_fcf_conversion(self):
        result = calculate_fcf_conversion_rate(
            80,
            100
        )

        self.assertEqual(result, 80)


    def test_fcf_zero_operating_profit(self):
        result = calculate_fcf_conversion_rate(
            100,
            0
        )

        self.assertIsNone(result)


    def test_capital_allocation_reinvestor(self):
        result = classify_capital_allocation(
            100,
            -50,
            -20
        )

        self.assertEqual(result, "Reinvestor")


    def test_capital_allocation_growth_debt(self):
        result = classify_capital_allocation(
            -100,
            -50,
            200
        )

        self.assertEqual(result, "Growth Funded by Debt")


if __name__ == "__main__":
    unittest.main()