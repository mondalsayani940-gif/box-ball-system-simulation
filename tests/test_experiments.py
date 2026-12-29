import unittest

from src.experiments import run_density_experiment


class TestExperiments(unittest.TestCase):

    def test_reproducibility(self):
        summary1, raw1 = run_density_experiment(
            densities=[0.2, 0.5, 0.8],
            length=50,
            repetitions=10,
            seed=2027,
        )

        summary2, raw2 = run_density_experiment(
            densities=[0.2, 0.5, 0.8],
            length=50,
            repetitions=10,
            seed=2027,
        )

        self.assertTrue(summary1.equals(summary2))
        self.assertTrue(raw1.equals(raw2))


if __name__ == "__main__":
    unittest.main()
