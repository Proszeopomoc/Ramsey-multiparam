"""Find candidate integral flows with HiGHS and verify the saved witnesses exactly."""
import argparse
import json
from pathlib import Path
import random

from profile_flow import system
from pentagon_histograms import exact_check


def verify(w):
    ns, flows = w["counts"], w["flows"]
    exact_check(ns, w["degree"])
    edges, rows = system(ns)
    assert len(flows) == len(edges)
    assert all(type(x) is int and x >= 0 for x in flows)
    assert all(x % 2 == 0 for (p,q),x in zip(edges,flows) if p == q)
    assert all(sum(a*flows[j] for j,a in row.items()) <= b for row,b,_ in rows)


def find(d, ns):
    import numpy as np
    from scipy.optimize import milp, Bounds, LinearConstraint
    from scipy.sparse import coo_matrix
    edges, rows = system(ns)
    scales = [1+int(p==q) for p,q in edges]
    i,j,v = [],[],[]
    for z,(term,_,_) in enumerate(rows):
        for col,c in term.items():
            i.append(z); j.append(col); v.append(c*scales[col])
    mat = coo_matrix((v,(i,j)),shape=(len(rows),len(edges))).tocsr()
    res = milp(np.zeros(len(edges)),integrality=np.ones(len(edges)),bounds=Bounds(0,np.inf),
               constraints=LinearConstraint(mat,-np.inf,[b for _,b,_ in rows]),options={"time_limit":60})
    if res.x is None:
        return None
    w = dict(degree=d, counts=ns, flows=[int(round(x))*s for x,s in zip(res.x,scales)])
    verify(w)
    return w


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--find",action="store_true")
    args=p.parse_args()
    path=Path("integer_flow_witnesses.json")
    if args.find:
        rng=random.Random(43)
        out=[]
        for d in (22,23,24):
            for attempt in range(10):
                ns=[1]*32
                for x in range(6):
                    ns[2*rng.randrange(16)+int(x<d-18)]+=1
                try: exact_check(ns,d)
                except AssertionError: continue
                w=find(d,ns)
                if w:
                    out.append(w)
                    print(d,"found",flush=True)
                    break
            else: raise RuntimeError(f"No verified witness for {d}")
        path.write_text(json.dumps(out)+"\n")
    for w in json.loads(path.read_text()):
        verify(w)
        print(w["degree"],42-w["degree"],"PASS",len(w["flows"]))
