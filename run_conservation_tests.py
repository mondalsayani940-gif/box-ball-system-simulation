"""Run deterministic conservation checks and print their results."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.bbs import step, total_balls
from src.solitons import soliton_sizes


def main() -> None:
    examples = [
        [1, 1, 1, 0, 0, 0],
        [1, 0, 1, 1, 0, 0, 0],
        [1, 1, 0, 1, 0, 0, 1, 0],
        [1, 0, 0, 1, 1, 0, 1, 0, 0],
    ]

    print("BBS conservation checks")
    print("=" * 60)

    for index, initial in enumerate(examples, start=1):
        updated = step(initial)
        mass_before = total_balls(initial)
        mass_after = total_balls(updated)
        spectrum_before = soliton_sizes(initial)
        spectrum_after = soliton_sizes(updated)

        assert mass_before == mass_after
        assert spectrum_before == spectrum_after

        print(f"Example {index}")
        print(f"  initial state:  {initial}")
        print(f"  updated state:  {updated}")
        print(f"  balls:          {mass_before} -> {mass_after}")
        print(f"  soliton sizes:  {spectrum_before} -> {spectrum_after}")
        print("  PASS\n")

    print("All deterministic checks passed.")


if __name__ == "__main__":
    main()
