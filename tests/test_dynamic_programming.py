import unittest

from algorithm_visualizer.dynamic_programming import kadane, longest_common_subsequence


class DynamicProgrammingTests(unittest.TestCase):
    def test_kadane_mixed_values(self):
        self.assertEqual(kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4]), (6, 3, 6))

    def test_kadane_all_negative(self):
        self.assertEqual(kadane([-8, -3, -6]), (-3, 1, 1))

    def test_kadane_empty_input(self):
        with self.assertRaises(ValueError):
            kadane([])

    def test_lcs(self):
        result = longest_common_subsequence("algorithm", "logarithm")
        self.assertEqual(len(result), 6)
        self.assertTrue(all(char in "algorithm" for char in result))


if __name__ == "__main__":
    unittest.main()
