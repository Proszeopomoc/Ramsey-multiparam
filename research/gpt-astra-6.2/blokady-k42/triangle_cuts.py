"""Necessary triangle inequalities for the common neighbourhood of each pentagon edge."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
from integer_flow import verify
from profile_flow import system
from pentagon_histograms import red


def cuts(ns):
    for a,b in combinations(range(5),2):
        color=int(red(a,b))
        types=[p for p in range(32) if ns[p] and (p>>a)&1==color and (p>>b)&1==color]
        for triple in combinations_with_replacement(types,3):
            if all(ns[p]>=n for p,n in Counter(triple).items()):
                yield a,b,color,triple


def inspect(w):
    verify(w)
    ns=w["counts"]
    pairs,_=system(ns)
    total=dict(zip(pairs,w["flows"]))
    tested=failed=0
    worst=Fraction(1)
    example=None
    for a,b,color,triple in cuts(ns):
        contrary=Fraction()
        for p,q in combinations(triple,2):
            cap=ns[p]*(ns[q]-int(p==q))
            density=Fraction(total[p,q],cap)
            contrary+=1-density if color else density
        tested+=1
        if contrary<1:
            failed+=1
            if contrary<worst:
                worst=contrary
                example=dict(anchor=[a,b],profiles=triple,anchor_red=color)
    return dict(degree=w["degree"],tested=tested,violations=failed,
                minimum=str(worst),example=example)


if __name__=="__main__":
    print(json.dumps([inspect(w) for w in json.loads(Path("integer_flow_witnesses.json").read_text())],indent=1))
