#!/usr/bin/env python3
"""Monte Carlo scaffold for SIP-12 parcel survivability."""
from __future__ import annotations

import random
from math import comb

N = 12


def analytic_any(q: float) -> float:
    return 1 - q ** N


def analytic_group(q: float) -> float:
    return (1 - q ** 4) ** 3


def analytic_at_least_k(q: float, k: int) -> float:
    return sum(comb(N, i) * ((1 - q) ** i) * (q ** (N - i)) for i in range(k, N + 1))


def monte_carlo(q: float, trials: int = 10000) -> dict[str, float]:
    any_survives = 0
    at_least_three = 0
    survivor_total = 0
    for _ in range(trials):
        survivors = sum(1 for _ in range(N) if random.random() >= q)
        survivor_total += survivors
        if survivors >= 1:
            any_survives += 1
        if survivors >= 3:
            at_least_three += 1
    return {
        "q": q,
        "trials": trials,
        "mean_survivors": survivor_total / trials,
        "any_recovery": any_survives / trials,
        "at_least_3": at_least_three / trials,
        "analytic_any": analytic_any(q),
        "analytic_group": analytic_group(q),
        "analytic_at_least_3": analytic_at_least_k(q, 3),
    }


def main() -> None:
    random.seed(1203)
    for q in (0.25, 0.50, 0.75, 0.90, 0.95):
        print(monte_carlo(q))


if __name__ == "__main__":
    main()
