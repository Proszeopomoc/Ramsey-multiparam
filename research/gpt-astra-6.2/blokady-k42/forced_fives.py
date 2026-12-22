"""Find a monochromatic five forced by the totals for pairs of profile classes."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from integer_flow import verify
from profile_flow import system
from pentagon_histograms import red


def inspect(w):
    verify(w)
    ns=w["counts"]
    classes=[p for p,n in enumerate(ns) for _ in range(n)]
    pairs,_=system(ns)
    total=dict(zip(pairs,w["flows"]))

    def fixed(i,j):
        if j<5: return int(red(i,j))
        if i<5: return classes[j-5]>>i & 1
        p,q=sorted((classes[i-5],classes[j-5]))
        f=total[p,q]
        if f==0: return 0
        if f==ns[p]*(ns[q]-int(p==q)): return 1
        return None

    g=[[0]*43 for _ in range(2)]
    for i,j in combinations(range(43),2):
        k=fixed(i,j)
        if k is not None:
            g[k][i] |= 1<<j
            g[k][j] |= 1<<i
    def cliques(g,mask,prefix=()):
        if len(prefix)==5:
            yield prefix
            return
        while mask.bit_count()>=5-len(prefix):
            bit=mask & -mask
            mask^=bit
            i=bit.bit_length()-1
            yield from cliques(g,mask & g[i],prefix+(i,))
    counts=Counter()
    first=None
    for k in (0,1):
        for S in cliques(g[k],(1<<43)-1):
            counts[sum(i<5 for i in S)]+=1
            if first is None:
                first=dict(vertices=S,red=k,profiles=[classes[i-5] for i in S if i>=5])
    return dict(degree=w["degree"],by_number_of_anchor_vertices=counts,example=first)

if __name__=="__main__":
    print(json.dumps([inspect(w) for w in json.loads(Path("integer_flow_witnesses.json").read_text())],indent=1))
