"""Refine the pentagon counts by adjoining a sixth vertex of known type."""
from functools import lru_cache
from itertools import product, combinations
import json
from pathlib import Path
from pentagon_histograms import RAMSEY, red


@lru_cache(None)
def cut_data(p):
    def colour(i,j):
        if i==5 or j==5:
            return (p >> min(i,j)) & 1
        return red(i,j)

    @lru_cache(None)
    def clique(labels,c):
        return max(n for n in range(len(labels)+1) for group in combinations(labels,n)
                   if all(colour(i,j)==c for i,j in combinations(group,2)))

    result=[]
    for pat in product((-1,0,1), repeat=5):
        partial = tuple(i for i,k in enumerate(pat) if k>=0)
        types = tuple(q for q in range(32) if all((q>>i)&1==pat[i] for i in partial))
        caps=[]
        for k in (0,1):
            fixed=pat+(k,)
            a,b=sorted((5-clique(tuple(i for i,c in enumerate(fixed) if c==1),1),
                        5-clique(tuple(i for i,c in enumerate(fixed) if c==0),0)))
            upper=b if a==2 else RAMSEY[a,b]
            inside=sum(fixed[v]==-1 and all(colour(v,i)==c for i,c in enumerate(fixed) if c>=0)
                       for v in range(5))
            caps.append(upper-1-inside)
        result.append((pat,types,*caps))
    return result


def red_intervals(ns,p):
    available=list(ns)
    available[p]-=1
    assert available[p]>=0
    bounds={}
    for pattern,types,blue_cap,red_cap in cut_data(p):
        occupied=tuple(q for q in types if available[q])
        total=sum(available[q] for q in occupied)
        lower=max(0,total-blue_cap)
        upper=min(total,red_cap)
        lo,hi=bounds.setdefault(occupied,((0,None),(total,None)))
        bounds[occupied]=((lower,pattern) if lower>lo[0] else lo,
                          (upper,pattern) if upper<hi[0] else hi)
    return bounds


def simple_obstruction(ns):
    for p,n in enumerate(ns):
        if not n:continue
        bounds=red_intervals(ns,p)
        for A,((lo,pat_a),_) in bounds.items():
            for B,(_, (hi,pat_b)) in bounds.items():
                if lo>hi and set(A)<=set(B):
                    return dict(profile=p,A=A,B=B,lower=lo,upper=hi,patternA=pat_a,patternB=pat_b)
    return None

if __name__=="__main__":
    for d,ns in json.loads(Path("pentagon_histograms.json").read_text()).items():
        print(d,simple_obstruction(ns))
