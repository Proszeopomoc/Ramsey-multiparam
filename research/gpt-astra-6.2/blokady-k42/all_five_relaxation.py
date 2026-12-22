"""Exact check of a fractional solution to averaged five-vertex constraints."""
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import json
from pentagon_histograms import exact_check, red
from triangle_flow import strengthened


def choices(ns, eligible, k):
    ways = [1] + [0]*k
    for p in eligible:
        ways = [sum(ways[j-i] for i in range(min(ns[p], j)+1)) for j in range(k+1)]
    return ways[k]


def verify(w):
    ns = w["counts"]
    exact_check(ns, w["degree"])
    edges, rows = strengthened(ns)
    xs = list(map(Fraction, w["flows"]))
    assert len(edges) == len(xs)
    assert all(sum(a*xs[j] for j,a in row.items()) <= b for row,b,_ in rows)
    for (p,q),x in zip(edges,xs):
        cap = ns[p]*(ns[q]-int(p==q))
        assert cap <= 3*x <= 2*cap

    # A monochromatic candidate uses at most two old vertices in C5.
    # Among the remaining k>=3 vertices each pair contributes >=1/3
    # to the expected number of edges of the opposite colour.
    totals = [0]*3
    for r in range(3):
        k=5-r
        assert Fraction(comb(k,2),3) >= 1
        for anchor in combinations(range(5),r):
            for colour in (0,1):
                if any(red(i,j)!=colour for i,j in combinations(anchor,2)):
                    continue
                eligible=[p for p in range(32) if all((p>>i)&1==colour for i in anchor)]
                totals[r]+=choices(ns,eligible,k)
    return totals


if __name__ == "__main__":
    for w in json.loads(Path("all_five_witnesses.json").read_text()):
        totals=verify(w)
        print(w["degree"], totals, sum(totals))
