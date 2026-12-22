"""Find and verify integral flows after imposing all pentagon-edge triangle cuts."""
import argparse
from fractions import Fraction
from itertools import combinations
from math import lcm
import json
from pathlib import Path
from integer_flow import verify
from profile_flow import system
from triangle_cuts import cuts, inspect


def strengthened(ns):
    pairs,rows=system(ns)
    index={pair:i for i,pair in enumerate(pairs)}
    for _,_,col,triple in cuts(ns):
        coeff={}
        for p,q in combinations(triple,2):
            j=index[p,q]
            coeff[j]=coeff.get(j,0)+Fraction(1,ns[p]*(ns[q]-int(p==q)))
        scale=lcm(*(x.denominator for x in coeff.values()))
        sign=1 if col else -1
        rows.append(({j:int(x*scale)*sign for j,x in coeff.items()},(2 if col else -1)*scale,None))
    return pairs,rows


def solve(w):
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import coo_matrix
    ns=w["counts"]
    pairs,rows=strengthened(ns)
    scales=[1+int(p==q) for p,q in pairs]
    ix=[];jx=[];values=[]
    for i,(row,_,_) in enumerate(rows):
        for j,c in row.items():
            ix.append(i);jx.append(j);values.append(c*scales[j])
    mat=coo_matrix((values,(ix,jx)),shape=(len(rows),len(pairs))).tocsr()
    res=milp(np.zeros(len(pairs)),integrality=np.ones(len(pairs)),bounds=Bounds(0,np.inf),
             constraints=LinearConstraint(mat,-np.inf,[b for _,b,_ in rows]),options={"time_limit":60})
    if res.x is None:
        return {"degree":w["degree"],"solver_status":res.message}
    candidate=dict(degree=w["degree"],counts=ns,flows=[int(round(x))*s for x,s in zip(res.x,scales)])
    verify(candidate)
    assert inspect(candidate)["violations"]==0
    return candidate


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--find",action="store_true")
    args=p.parse_args()
    file=Path("triangle_flow_witnesses.json")
    if args.find:
        results=[solve(w) for w in json.loads(Path("integer_flow_witnesses.json").read_text())]
        file.write_text(json.dumps(results)+"\n")
    for w in json.loads(file.read_text()):
        if "flows" not in w:
            print(w)
        else:
            assert inspect(w)["violations"]==0
            print(w["degree"],"PASS",inspect(w)["tested"])
