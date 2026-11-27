"""Arithmetic reproduction of the two historical SFS snapshots (standard library only)."""

from fractions import Fraction
from math import exp


# Rows and columns follow the order printed in section 2.3 of the February case.
STATES = ("S0", "S1", "S1'", "S2", "S3", "S4", "S5")
PERCENT_MATRIX = (
    (85, 10, 3, 2, 0, 0, 0),
    (20, 50, 20, 8, 2, 0, 0),
    (5, 10, 40, 30, 12, 2, 1),
    (0, 5, 10, 35, 40, 8, 2),
    (0, 0, 0, 10, 50, 35, 5),
    (15, 30, 15, 20, 10, 8, 2),
    (0, 0, 0, 0, 0, 0, 100),
)
WEIGHTS = (15, 12, 12, 11, 10, 10, 8, 8, 7, 7)
MONTHLY_INDICATORS = {
    "February": (84, 82, 80, 79, 77, 75, 73, 71, 68, 63),
    "March": (84, 86, 84, 79, 81, 79, 91, 77, 71, 63),
}


def advance(distribution, matrix):
    """Move surviving probability mass forward one month."""
    return tuple(sum(mass * transition for mass, transition in zip(distribution, column))
                 for column in zip(*matrix))


def report():
    assert all(len(row) == len(STATES) and sum(row) == 100 for row in PERCENT_MATRIX)
    matrix = tuple(tuple(Fraction(p, 100) for p in row) for row in PERCENT_MATRIX)
    start = STATES.index("S1'")
    target = STATES.index("S3")
    distribution = tuple(Fraction(i == start) for i in range(len(STATES)))
    # Q omits ALL target states. Lost mass counts first entries in S3, S4 or S5.
    submatrix = tuple(row[:target] for row in matrix[:target])
    surviving = distribution[:target]
    first_median_month = None
    print("Month    ever S3+    in S3+     in S5")
    for month in range(1, 25):
        distribution = advance(distribution, matrix)
        surviving = advance(surviving, submatrix)
        first_entry = 1 - sum(surviving)
        occupancy = sum(distribution[target:])
        assert sum(distribution) == 1 and 0 <= occupancy <= first_entry <= 1
        if first_median_month is None and first_entry >= Fraction(1, 2):
            first_median_month = month
        if month in (2, 3, 6, 12, 24):
            print(f"{month:5} {float(first_entry):10.4%} {float(occupancy):10.4%} "
                  f"{float(distribution[-1]):10.4%}")
    print(f"Median first-entry month: {first_median_month}")

    assert sum(WEIGHTS) == 100
    for period, values in MONTHLY_INDICATORS.items():
        assert len(values) == len(WEIGHTS)
        weighted_share = Fraction(sum(w * v for w, v in zip(WEIGHTS, values)), 10000)
        alpha = 1 / (1 + exp(-5 * (float(weighted_share) - 0.5)))
        print(f"{period}: weighted mean {float(weighted_share):.2%}, alpha {alpha:.6f}")


if __name__ == "__main__":
    report()
