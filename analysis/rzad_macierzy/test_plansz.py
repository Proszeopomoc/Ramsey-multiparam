"""Wyprowadzenie kandydatów z plansz 3 × 3, 4 × 4 i 5 × 5."""
from itertools import permutations
from math import prod


def det(matrix):
    """Wzór Leibniza wystarcza do obliczeń na najwyżej pięciu wierszach."""
    n = len(matrix)
    total = 0
    for p in permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        total += (-1)**inversions * prod(matrix[i][p[i]] for i in range(n))
    return total


def test_plansz():
    table = [
        [1, 1, 1, 1, 1],
        [1, 2, 3, 4, 5],
        [1, 3, 6, 9, 14],
        [1, 4, 9, 18, 25],
        [1, 5, 14, 25, None],
    ]
    for n, expected in [(3, 5), (4, 14), (5, 43)]:
        block = [row[:n] for row in table[:n]]
        known = block[-1][-1]
        # Wyznacznik zależy liniowo od jednego wpisu w rogu.
        block[-1][-1] = 0
        intercept = det(block)
        slope = det([row[:-1] for row in block[:-1]])
        candidate, remainder = divmod(-intercept, slope)
        assert remainder == 0 and candidate == expected
        block[-1][-1] = candidate
        assert det(block) == 0
        print(f"{n} × {n}   det = {slope}·x {intercept:+d}   "
              f"zero dla {candidate}   znane pole {known or '?'}")

    # A u = b, gdzie 2u ma współrzędne całkowite.
    doubled = [4, -11, 8, 1]
    for row in table[:4]:
        assert sum(a*b for a, b in zip(row, doubled)) == 2*row[4]
    assert sum(a*b for a, b in zip(table[4], doubled)) == 2*candidate


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Uruchom bez -O")
    test_plansz()
