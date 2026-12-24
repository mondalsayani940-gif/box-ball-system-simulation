"""Create a space-time diagram for a sample BBS configuration."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import matplotlib.pyplot as plt
import numpy as np

from src.bbs import step


def main() -> None:
    state = [1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 0]
    number_of_steps = 12
    states = [state]

    for _ in range(number_of_steps):
        state = step(state)
        states.append(state)

    width = max(map(len, states)) + 2
    matrix = np.zeros((len(states), width), dtype=int)
    for time, configuration in enumerate(states):
        matrix[time, : len(configuration)] = configuration

    output = Path("results/figures")
    output.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(11, 5))
    ax.imshow(matrix, aspect="auto", interpolation="nearest", origin="lower")
    ax.set(
        xlabel="Box position",
        ylabel="Time step",
        title="Space-time evolution of the box-ball system",
    )
    fig.tight_layout()
    fig.savefig(output / "bbs_space_time_diagram.png", dpi=200)
    plt.close(fig)
    print("Saved results/figures/bbs_space_time_diagram.png")


if __name__ == "__main__":
    main()
