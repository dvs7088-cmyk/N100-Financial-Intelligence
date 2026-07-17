import unittest

from src.analytics.ratios import (
    net_profit_margin,
    operating_profit_margin,
    return_on_equity,
    return_on_capital_employed,
    return_on_assets
)


class TestRatios(unittest.TestCase):

    def test_net_profit_margin(self):
        self.assertEqual(net_profit_margin(200, 1000), 20.0)

    def test_net_profit_margin_zero_sales(self):
        self.assertIsNone(net_profit_margin(200, 0))

    def test_operating_profit_margin(self):
        self.assertEqual(operating_profit_margin(250, 1000), 25.0)

    def test_operating_profit_margin_zero_sales(self):
        self.assertIsNone(operating_profit_margin(250, 0))

    def test_return_on_equity(self):
        self.assertEqual(return_on_equity(300, 100, 900), 30.0)

    def test_return_on_equity_negative(self):
        self.assertIsNone(return_on_equity(300, -100, 50))

    def test_return_on_capital_employed(self):
        self.assertEqual(
            return_on_capital_employed(350, 100, 900, 500),
            23.33
        )

    def test_return_on_assets(self):
        self.assertEqual(return_on_assets(300, 2000), 15.0)

    def test_return_on_assets_zero(self):
        self.assertIsNone(return_on_assets(300, 0))


if __name__ == "__main__":
    unittest.main()