import unittest

from string_stats import normalize_tokens, top_tokens


class HiddenStringStatsTests(unittest.TestCase):
    def test_stop_words_are_case_insensitive(self):
        self.assertEqual(normalize_tokens("The red THE blue", stop_words={"the"}), ["red", "blue"])

    def test_ties_keep_first_seen_order(self):
        self.assertEqual(top_tokens("beta alpha beta alpha gamma", n=3), [("beta", 2), ("alpha", 2), ("gamma", 1)])

    def test_rejects_non_positive_n(self):
        with self.assertRaises(ValueError):
            top_tokens("alpha beta", n=0)

    def test_splits_mixed_separators(self):
        self.assertEqual(normalize_tokens("A/B--c.d"), ["a", "b", "c", "d"])


if __name__ == "__main__":
    unittest.main()
