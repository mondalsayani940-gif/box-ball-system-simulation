"""Run Monte Carlo experiments and create summary plots."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import matplotlib.pyplot as plt
import numpy as np

from src.experiments import run_density_experiment, save_experiment


def main() -> None:
    densities = np.round(np.arange(0.1, 1.0, 0.1), 2)
    summary, raw = run_density_experiment(
        densities=densities,
        length=300,
        repetitions=100,
        seed=2027,
    )
    save_experiment(summary, raw)

    figure_dir = Path("results/figures")
    figure_dir.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.errorbar(
        summary["density"],
        summary["mean_number_of_solitons"],
        yerr=summary["sd_number_of_solitons"],
        marker="o",
        capsize=4,
    )
    ax.set(
        xlabel="Initial ball density (p)",
        ylabel="Mean number of solitons",
        title="Soliton count versus initial density",
    )
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(figure_dir / "soliton_count_vs_density.png", dpi=200)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.errorbar(
        summary["density"],
        summary["mean_longest_soliton"],
        yerr=summary["sd_longest_soliton"],
        marker="o",
        capsize=4,
    )
    ax.axvline(0.5, linestyle="--", label="p = 0.5")
    ax.set(
        xlabel="Initial ball density (p)",
        ylabel="Mean longest-soliton size",
        title="Longest soliton versus initial density",
    )
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(figure_dir / "longest_soliton_vs_density.png", dpi=200)
    plt.close(fig)

    print(summary.to_string(index=False))
    print("\nSaved CSV files in results/tables/")
    print("Saved figures in results/figures/")


if __name__ == "__main__":
    main()
