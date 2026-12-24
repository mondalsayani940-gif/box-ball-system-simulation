"""Core dynamics for the capacity-one Takahashi–Satsuma box-ball system."""

from typing import Iterable, List


def validate_state(state: Iterable[int]) -> List[int]:
    """Return state as a list after checking that every site is 0 or 1."""
    values = list(state)
    if any(value not in (0, 1) for value in values):
        raise ValueError("A capacity-one BBS state must contain only 0s and 1s.")
    return values


def step(state: Iterable[int]) -> List[int]:
    """
    Apply one left-to-right carrier sweep.

    The input is a finite binary word, interpreted as having infinitely many
    empty sites to its right. We append one empty site per ball, which is
    sufficient for the carrier to unload completely in this sweep.
    Trailing zeros are removed from the returned representation.
    """
    current = validate_state(state)
    ball_count = sum(current)
    if ball_count == 0:
        return []

    work = current + [0] * ball_count
    carrier = 0

    for index in range(len(work)):
        if work[index] == 1:
            work[index] = 0
            carrier += 1
        elif carrier > 0:
            work[index] = 1
            carrier -= 1

    if carrier != 0:
        raise RuntimeError("Carrier did not empty; increase the padded tail.")

    while work and work[-1] == 0:
        work.pop()

    return work


def evolve(state: Iterable[int], steps: int) -> List[int]:
    """Apply `steps` BBS updates and return the final finite word."""
    if steps < 0:
        raise ValueError("steps must be non-negative")
    current = validate_state(state)
    for _ in range(steps):
        current = step(current)
    return current


def total_balls(state: Iterable[int]) -> int:
    """Return the number of balls in a configuration."""
    return sum(validate_state(state))
