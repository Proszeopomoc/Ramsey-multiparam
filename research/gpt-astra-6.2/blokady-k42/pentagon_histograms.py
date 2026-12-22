"""Exact necessary inequalities for 32 neighbourhood types of an induced red C5.

--find uses SciPy/HiGHS to propose integer witnesses. Verification uses
only the standard library and exact arithmetic.
"""
from itertools import product, combinations
import argparse
import json
from pathlib import Path

N = 5
FULL = (1 << N)-1
RAMSEY = {(3,3):6, (3,4):9, (3,5):14, (4,4):18, (4,5):25}


def red(i,j):
    return (i-j) % 5 in (1,4)


def largest_clique(vertices, color):
    return max(len(S) for k in range(len(vertices)+1) for S in combinations(vertices,k)
               if all(red(i,j) == color for i,j in combinations(S,2)))


def constraints():
    cuts = []
    for pattern in product((-1,0,1), repeat=5):
        R = [i for i,t in enumerate(pattern) if t==1]
        B = [i for i,t in enumerate(pattern) if t==0]
        if not (R or B):
            continue
        r = sum(1 << i for i in R)
        b = sum(1 << i for i in B)
        key = tuple(sorted((5-largest_clique(R,True),5-largest_clique(B,False))))
        bound = RAMSEY[key]-1
        inside = sum(pattern[v]==-1 and all(red(v,i) for i in R) and
                     all(not red(v,i) for i in B) for v in range(5))
        covered = [p for p in range(32) if p & r == r and p & b == 0]
        cuts.append((covered, bound-inside))
    return cuts


def exact_check(counts, degree):
    assert len(counts)==32 and all(type(n) is int and n >= 0 for n in counts)
    assert sum(counts)==38
    assert 2+sum(n for p,n in enumerate(counts) if p&1)==degree
    for profiles,upper in constraints():
        assert sum(counts[p] for p in profiles)<=upper


def find(degree):
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp
    cuts=constraints()
    matrix=[[int(i in ids) for i in range(32)] for ids,_ in cuts]
    matrix += [[1]*32,[i & 1 for i in range(32)]]
    lower=[-np.inf]*len(cuts)+[38,degree-2]
    upper=[u for _,u in cuts]+[38,degree-2]
    result=milp(c=np.zeros(32),integrality=np.ones(32),bounds=Bounds(0,38),
                constraints=LinearConstraint(matrix,lower,upper))
    if result.x is None:
        raise RuntimeError(result.message)
    ns=[int(round(x)) for x in result.x]
    exact_check(ns,degree)
    return ns


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("json",type=Path)
    p.add_argument("--find",action="store_true")
    args=p.parse_args()
    if args.find:
        args.json.write_text(json.dumps({d:find(d) for d in (22,23,24)},indent=1)+"\n")
    data=json.loads(args.json.read_text())
    for d in (22,23,24):
        exact_check(data[str(d)],d)
        print(d,42-d,"PASS",len(constraints()))
