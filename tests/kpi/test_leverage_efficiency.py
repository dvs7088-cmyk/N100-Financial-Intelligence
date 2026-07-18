import unittest

from src.analytics.ratios import (
    debt_to_equity,
    high_leverage_flag,
    interest_coverage_ratio,
    icr_label,
    icr_warning_flag,
    net_debt,
    asset_turnover
)


class TestLeverageEfficiency(unittest.TestCase):

    def test_debt_to_equity(self):
        self.assertEqual(debt_to_equity(500, 200, 300), 1.0)

    def test_debt_to_equity_debt_free(self):
        self.assertEqual(debt_to_equity(0, 200, 300), 0.0)

    def test_debt_to_equity_negative_equity(self):
        self.assertIsNone(debt_to_equity(500, -100, 50))

    def test_interest_coverage_ratio(self):
        self.assertEqual(
            interest_coverage_ratio(400, 100, 100),
            5.0
        )

    def test_interest_zero(self):
        self.assertIsNone(
            interest_coverage_ratio(400, 100, 0)
        )

    def test_icr_label(self):
        self.assertEqual(icr_label(0), "Debt Free")

    def test_icr_warning_flag(self):
        self.assertTrue(icr_warning_flag(1.2))
        self.assertFalse(icr_warning_flag(2.0))

    def test_high_leverage_flag(self):
        self.assertTrue(high_leverage_flag(6.0, "Technology"))
        self.assertFalse(high_leverage_flag(6.0, "Financials"))

    def test_net_debt(self):
        self.assertEqual(net_debt(800, 300), 500)

    def test_asset_turnover(self):
        self.assertEqual(asset_turnover(1000, 500), 2.0)

    def test_asset_turnover_zero(self):
        self.assertIsNone(asset_turnover(1000, 0))


if __name__ == "__main__":
    unittest.main()
    