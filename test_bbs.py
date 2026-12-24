import unittest

from src.bbs import step, evolve, total_balls
from src.solitons import (
    elimination_profile,
    soliton_sizes,
    soliton_size_counts,
    number_of_solitons,
    longest_soliton,
)


class TestBoxBallSystem(unittest.TestCase):
    def test_empty_state(self):
        self.assertEqual(step([]), [])

    def test_mass_conservation(self):
        examples = [
            [1, 1, 1, 0, 0, 0],
            [1, 0, 1, 1, 0, 0, 0],
            [1, 1, 0, 1, 0, 0, 1, 0],
            [1, 0, 0, 1, 1, 0, 1, 0, 0],
        ]
        for state in examples:
            self.assertEqual(total_balls(state), total_balls(step(state)))

    def test_isolated_soliton_moves_by_its_size(self):
        for size in range(1, 8):
            initial = [1] * size + [0] * size
            expected = [0] * size + [1] * size
            self.assertEqual(step(initial), expected)

    def test_known_soliton_decomposition(self):
        # A block of three balls followed by three holes is one 3-soliton.
        state = [1, 1, 1, 0, 0, 0]
        self.assertEqual(elimination_profile(state), [1, 1, 1])
        self.assertEqual(soliton_sizes(state), [3])
        self.assertEqual(number_of_solitons(state), 1)
        self.assertEqual(longest_soliton(state), 3)

    def test_soliton_spectrum_is_conserved(self):
        examples = [
            [1, 1, 1, 0, 0, 0],
            [1, 0, 1, 1, 0, 0, 0],
            [1, 1, 0, 1, 0, 0, 1, 0],
            [1, 0, 0, 1, 1, 0, 1, 0, 0],
            [1, 1, 1, 1, 0, 0, 0, 0, 1, 0],
        ]
        for state in examples:
            self.assertEqual(soliton_sizes(state), soliton_sizes(step(state)))

    def test_spectrum_after_multiple_steps(self):
        initial = [1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 0]
        self.assertEqual(soliton_sizes(initial), soliton_sizes(evolve(initial, 5)))

    def test_invalid_state_rejected(self):
        with self.assertRaises(ValueError):
            step([1, 2, 0])

    def test_size_counts(self):
        counts = soliton_size_counts([1, 1, 1, 0, 0, 0])
        self.assertEqual(counts, {3: 1})


if __name__ == "__main__":
    unittest.main()
