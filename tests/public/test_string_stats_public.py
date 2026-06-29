import unittest

from string_stats import normalize_tokens, top_tokens


class PublicStringStatsTests(unittest.TestCase):
    def test_normalizes_punctuation_and_case(self):
        self.assertEqual(normalize_tokens("Red, RED blue!"), ["red", "red", "blue"])

    def test_orders_by_frequency(self):
        self.assertEqual(top_tokens("red blue red green blue red", n=2), [("red", 3), ("blue", 2)])


if __name__ == "__main__":
    unittest.main()
