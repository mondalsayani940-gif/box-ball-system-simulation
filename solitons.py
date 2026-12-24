"""Soliton decomposition using repeated adjacent-10 elimination."""

from typing import Dict, Iterable, List


def elimination_profile(state: Iterable[int]) -> List[int]:
    """
    Return rho_k: number of adjacent 10 pairs removed in elimination round k.

    In each round, scan from left to right and remove non-overlapping adjacent
    `10` pairs. Continue until no such pair remains.
    """
    word = list(state)
    if any(value not in (0, 1) for value in word):
        raise ValueError("Soliton decomposition requires a binary state.")

    # The finite word represents a configuration on an infinite lattice.
    # Include enough empty boxes on the right to expose the soliton tails.
    word.extend([0] * sum(word))
    profile: List[int] = []

    while True:
        reduced: List[int] = []
        removed = 0
        index = 0

        while index < len(word):
            if index + 1 < len(word) and word[index] == 1 and word[index + 1] == 0:
                removed += 1
                index += 2
            else:
                reduced.append(word[index])
                index += 1

        if removed == 0:
            break

        profile.append(removed)
        word = reduced

    return profile


def soliton_sizes(state: Iterable[int]) -> List[int]:
    """
    Return the soliton sizes in non-increasing order.

    If rho_k is the number of solitons of size at least k, then the number
    of solitons of exact size k is rho_k - rho_(k+1).
    """
    profile = elimination_profile(state)
    sizes: List[int] = []

    for k, count_at_least_k in enumerate(profile, start=1):
        count_at_least_next = profile[k] if k < len(profile) else 0
        exact_count = count_at_least_k - count_at_least_next
        sizes.extend([k] * exact_count)

    return sorted(sizes, reverse=True)


def soliton_size_counts(state: Iterable[int]) -> Dict[int, int]:
    """Return {soliton_size: number_of_solitons_of_that_size}."""
    counts: Dict[int, int] = {}
    for size in soliton_sizes(state):
        counts[size] = counts.get(size, 0) + 1
    return dict(sorted(counts.items()))


def number_of_solitons(state: Iterable[int]) -> int:
    """Return the total number of solitons."""
    profile = elimination_profile(state)
    return profile[0] if profile else 0


def longest_soliton(state: Iterable[int]) -> int:
    """Return the largest soliton size, or zero for the empty state."""
    profile = elimination_profile(state)
    return len(profile)
