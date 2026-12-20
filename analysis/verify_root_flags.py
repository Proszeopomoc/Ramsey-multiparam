"""Verify an upper-bound certificate using only Python integer arithmetic."""
import json
import sys
from itertools import combinations, permutations
from collections import defaultdict

PAIRS = {k: list(combinations(range(k), 2)) for k in (4, 5, 6)}
RAMSEY = {(1, t): 1 for t in range(1, 6)}
RAMSEY.update({(2, t): t for t in range(2, 6)})
RAMSEY.update({(3, 3): 6, (3, 4): 9, (3, 5): 14, (4, 4): 18, (4, 5): 32})


def subgraph(mask, indices):
    return sum(((mask >> i) & 1) << j for j, i in enumerate(indices))


def edge(mask, k, i, j):
    return (mask >> PAIRS[k].index(tuple(sorted((i, j))))) & 1


def largest_clique(mask, vertices, colour):
    return max(size for size in range(len(vertices) + 1)
               for group in combinations(vertices, size)
               if all(edge(mask, 5, i, j) == colour for i, j in combinations(group, 2)))


def score_tables(cert):
    n = cert['n']
    caps = defaultdict(int)
    squares = defaultdict(int)
    for root, pattern, weight in cert['caps']:
        assert 0 <= root < 1024 and weight >= 0 and len(pattern) == 5
        assert set(pattern) <= {-1, 0, 1} and any(c >= 0 for c in pattern)
        red, blue = ([i for i, c in enumerate(pattern) if c == colour] for colour in (1, 0))
        pair = tuple(sorted((5-largest_clique(root, red, 1), 5-largest_clique(root, blue, 0))))
        limit = RAMSEY[pair] - 1
        inside = sum(all(c == -1 or (i != w and edge(root, 5, i, w) == c)
                         for i, c in enumerate(pattern)) for w in range(5))
        for p in range(32):
            fits = all(c == -1 or (p >> i) & 1 == c for i, c in enumerate(pattern))
            caps[root, p] += weight * ((n-5)*fits + inside - limit)
    for root, v, weight in cert['squares']:
        assert 0 <= root < 64 and len(v) == 16 and weight >= 0
        for p in range(16):
            for q in range(16):
                squares[root, p, q] -= weight * (v[p]**2 + (n-5)*v[p]*v[q])
    return caps, squares


def verify(cert):
    caps, squares = score_tables(cert)
    pairs = PAIRS[6]
    def positions(p):
        return [pairs.index(tuple(sorted(e))) for e in p]
    root5, root4 = [positions(PAIRS[k]) for k in (5, 4)]
    p5, p4, q4 = [positions([(i,j) for i in range(k)]) for k,j in ((5,5),(4,4),(4,5))]
    forbidden = [sum(1 << i for i in positions(combinations(S, 2)))
                 for S in combinations(range(6), 5)]
    relabel = [positions((p[i],p[j]) for i,j in pairs) for p in permutations(range(6))]
    seen = set()
    minima = []
    for g in range(1 << 15):
        if g in seen or any((g & mask) in (0, mask) for mask in forbidden):
            continue
        orbit = {subgraph(g, order) for order in relabel}
        seen.update(orbit)
        total = sum(caps[subgraph(h, root5), subgraph(h, p5)]
                    + squares[subgraph(h, root4), subgraph(h, p4), subgraph(h, q4)]
                    for h in orbit)
        ordered_score = total * (720 // len(orbit))
        if ordered_score <= 0:
            raise ValueError(f'Certificate fails on graph mask {g}: {ordered_score}')
        minima.append(ordered_score)
    assert len(minima) == 144
    print(f"n={cert['n']}, types={len(minima)}, minimum ordered score={min(minima)}")


if __name__ == '__main__':
    with open(sys.argv[1]) as source:
        verify(json.load(source))
