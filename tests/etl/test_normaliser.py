import unittest
from src.etl.normaliser import normalize_year, normalize_ticker


class TestNormaliser(unittest.TestCase):

    def test_normalize_year(self):
        self.assertEqual(normalize_year(2024), 2024)
        self.assertEqual(normalize_year("2023"), 2023)
        self.assertEqual(normalize_year("2022"), 2022)
        self.assertEqual(normalize_year("abc"), None)

    def test_normalize_ticker(self):
        self.assertEqual(normalize_ticker("tcs"), "TCS")
        self.assertEqual(normalize_ticker(" infosys "), "INFOSYS")
        self.assertEqual(normalize_ticker("HDFCBANK"), "HDFCBANK")
        self.assertEqual(normalize_ticker(None), "")


if __name__ == "__main__":
    unittest.main()
    