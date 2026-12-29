
import unittest

from src.solitons import (
    elimination_profile,
    soliton_sizes,
    soliton_size_counts,
    number_of_solitons,
    longest_soliton,
)


class TestSolitonDecomposition(unittest.TestCase):

    def test_empty_state(self):
        self.assertEqual(elimination_profile([]), [])
        self.assertEqual(soliton_sizes([]), [])

    def test_single_ball(self):
        self.assertEqual(soliton_sizes([1]), [1])

    def test_isolated_size_two_soliton(self):
        self.assertEqual(soliton_sizes([1, 1, 0, 0]), [2])

    def test_isolated_size_three_soliton(self):
        self.assertEqual(soliton_sizes([1, 1, 1, 0, 0, 0]), [3])

    def test_two_separated_solitons(self):
        state = [1, 1, 0, 0, 1, 0]
        self.assertEqual(soliton_sizes(state), [2, 1])

    def test_soliton_size_counts(self):
        state = [1, 1, 0, 0, 1, 0]
        self.assertEqual(soliton_size_counts(state), {1: 1, 2: 1})

    def test_number_of_solitons(self):
        state = [1, 1, 0, 0, 1, 0]
        self.assertEqual(number_of_solitons(state), 2)

    def test_longest_soliton(self):
        state = [1, 1, 0, 0, 1, 0]
        self.assertEqual(longest_soliton(state), 2)


if __name__ == "__main__":
    unittest.main()
