"""Find and independently check an exact rational obstruction for a fixed histogram.

For a pair of different profile classes, the variable is their number of red
edges. Inside one class the variable counts ordered red incidences, twice
the number of internal red edges. All constraints are written as A*x <= b.
"""
from fractions import Fraction
from functools import reduce
from itertools import combinations_with_replacement
from math import gcd,lcm
from pathlib import Path
import json
from profile_rows import red_intervals


def system(ns):
    occupied=[p for p,n in enumerate(ns) if n]
    edges=list(combinations_with_replacement(occupied,2))
    index={pair:i for i,pair in enumerate(edges)}
    rows=[]
    def add(entries,rhs,meaning):
        rows.append((entries,rhs,meaning))
    for p in occupied:
        for qs,((lo,pat_a),(hi,pat_b)) in red_intervals(ns,p).items():
            support=[index[min(p,q),max(p,q)] for q in qs]
            add({j:-1 for j in support},-ns[p]*lo,(p,list(qs),"lower",pat_a))
            add({j:1 for j in support},ns[p]*hi,(p,list(qs),"upper",pat_b))
    for j,(p,q) in enumerate(edges):
        add({j:-1},0,("nonnegative",p,q))
        add({j:1},ns[p]*(ns[q]-int(p==q)),("capacity",p,q))
    return edges,rows


def verify(ns, cert):
    edges,rows=system(ns)
    total=[0]*len(edges)
    rhs=0
    assert cert and len(cert)==len({i for i,_ in cert})
    for i,mu in cert:
        assert type(i) is int and 0<=i<len(rows) and type(mu) is int and mu>0
        row,b,_=rows[i]
        for j,c in row.items():
            total[j]+=mu*c
        rhs+=mu*b
    assert not any(total) and rhs<0
    return rhs


def solve(ns):
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    edges,rows=system(ns)
    a=[];b=[];values=[]
    for i,(r,rhs,_) in enumerate(rows):
        for j,c in r.items():
            a.append(j);b.append(i);values.append(c)
        a.append(len(edges));b.append(i);values.append(rhs)
    mat=coo_matrix((values,(a,b)),shape=(len(edges)+1,len(rows))).tocsr()
    sol=linprog(np.ones(len(rows)),A_eq=mat,b_eq=[0]*len(edges)+[-1],bounds=(0,None),method="highs")
    if not sol.success:return None
    used=[(i,Fraction(float(v)).limit_denominator(1000000)) for i,v in enumerate(sol.x) if v>1e-10]
    multiple=lcm(*(w.denominator for _,w in used))
    cert=[(i,int(w*multiple)) for i,w in used]
    divisor=reduce(gcd,(w for _,w in cert))
    cert=[(i,w//divisor) for i,w in cert]
    verify(ns,cert)
    return cert

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--find",action="store_true")
    args=parser.parse_args()
    counts=json.loads(Path("pentagon_histograms.json").read_text())
    path=Path("profile_flow_certificates.json")
    if args.find:
        path.write_text(json.dumps({d:solve(ns) for d,ns in counts.items()},indent=1)+"\n")
    for d,cert in json.loads(path.read_text()).items():
        print(d, ("no certificate" if cert is None else (len(cert),verify(counts[d],cert))))
