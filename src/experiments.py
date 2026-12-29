
"""Monte Carlo experiments for soliton statistics across ball densities."""

from collections import Counter
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd

from src.solitons import soliton_sizes


def bernoulli_state(
    length: int,
    density: float,
    rng: np.random.Generator
) -> list[int]:
    """Generate a length-N binary state with independent Bernoulli(density) sites."""

    if length <= 0:
        raise ValueError("length must be positive")

    if not 0.0 <= density <= 1.0:
        raise ValueError("density must lie in [0, 1]")

    return (rng.random(length) < density).astype(int).tolist()


def run_density_experiment(
    densities: Iterable[float],
    length: int = 300,
    repetitions: int = 100,
    seed: int = 2027,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Run independent Bernoulli initial states at each density.

    Returns:
      summary: one row per density with Monte Carlo summaries;
      raw: one row per replicate, including the full soliton-size histogram
           encoded as a semicolon-separated string.
    """

    if repetitions <= 0:
        raise ValueError("repetitions must be positive")

    # Validate experiment parameters
    if length <= 0:
        raise ValueError("length must be positive")

    densities = list(densities)

    if not densities:
        raise ValueError("densities must not be empty")

    if any(not 0.0 <= float(d) <= 1.0 for d in densities):
        raise ValueError("all densities must lie in [0, 1]")

    # Initialise reproducible random number generator
    rng = np.random.default_rng(seed)

    summary_rows = []
    raw_rows = []

    for density in densities:

        soliton_counts = []
        longest_sizes = []
        ball_counts = []

        for replicate in range(repetitions):

            state = bernoulli_state(length, float(density), rng)

            sizes = soliton_sizes(state)
            histogram = Counter(sizes)

            ball_counts.append(sum(state))
            soliton_counts.append(len(sizes))
            longest_sizes.append(max(sizes, default=0))

            histogram_text = ";".join(
                f"{size}:{count}"
                for size, count in sorted(histogram.items())
            )

            raw_rows.append(
                {
                    "density": density,
                    "replicate": replicate,
                    "balls": sum(state),
                    "number_of_solitons": len(sizes),
                    "longest_soliton": max(sizes, default=0),
                    "soliton_size_counts": histogram_text,
                }
            )

        soliton_array = np.asarray(soliton_counts, dtype=float)
        longest_array = np.asarray(longest_sizes, dtype=float)

        summary_rows.append(
            {
                "density": density,
                "length": length,
                "repetitions": repetitions,
                "mean_ball_count": float(np.mean(ball_counts)),
                "mean_number_of_solitons": float(
                    np.mean(soliton_array)
                ),
                "sd_number_of_solitons": float(
                    np.std(soliton_array, ddof=1)
                ) if repetitions > 1 else 0.0,
                "mean_longest_soliton": float(
                    np.mean(longest_array)
                ),
                "sd_longest_soliton": float(
                    np.std(longest_array, ddof=1)
                ) if repetitions > 1 else 0.0,
                "median_longest_soliton": float(
                    np.median(longest_array)
                ),
                "q90_longest_soliton": float(
                    np.quantile(longest_array, 0.90)
                ),
            }
        )

    return pd.DataFrame(summary_rows), pd.DataFrame(raw_rows)


def save_experiment(
    summary: pd.DataFrame,
    raw: pd.DataFrame,
    output_dir: str = "results/tables",
) -> None:
    """Save summary and replicate-level CSV files."""

    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    summary.to_csv(
        output / "density_summary.csv",
        index=False
    )

    raw.to_csv(
        output / "density_replicates.csv",
        index=False
    )
