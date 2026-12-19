# (5,5) vertex-level recursion using the K4-level (4,5) edge bounds.
import sys, functools, numpy as np
sys.path.insert(0,'.')
from k4_45 import edges45
from scipy.optimize import milp, LinearConstraint, Bounds
from math import comb
E45={m:edges45(m) for m in range(0,30)}
E45={m:e for m,e in E45.items() if e}
print("E(4,5,m) K4-level:",{m:E45[m] for m in range(20,30) if m in E45},flush=True)
def feasible55(n):
    ds=[d for d in range(n) if d in E45 and n-1-d in E45]
    if not ds: return False
    k=len(ds); nv=k+2; rows=[];lo=[];hi=[]
    def row(): return np.zeros(nv)
    r=row(); r[:k]=1; rows.append(r); lo.append(n); hi.append(n)
    # 3TR in [sum 1*Emin, sum Emax] over red nbhds (4,5); 3TB over blue nbhds (4,5 by symmetry)
    r=row(); r[:k]=[E45[d][0] for d in ds]; r[k]=-3; rows.append(r); lo.append(-np.inf); hi.append(0)
    r=row(); r[:k]=[E45[d][1] for d in ds]; r[k]=-3; rows.append(r); lo.append(0); hi.append(np.inf)
    r=row(); r[:k]=[E45[n-1-d][0] for d in ds]; r[k+1]=-3; rows.append(r); lo.append(-np.inf); hi.append(0)
    r=row(); r[:k]=[E45[n-1-d][1] for d in ds]; r[k+1]=-3; rows.append(r); lo.append(0); hi.append(np.inf)
    r=row(); r[:k]=[d*(n-1-d) for d in ds]; r[k]=2; r[k+1]=2; rows.append(r); lo.append(2*comb(n,3)); hi.append(2*comb(n,3))
    res=milp(np.zeros(nv),constraints=LinearConstraint(np.array(rows),lo,hi),integrality=np.ones(nv),bounds=Bounds(0,np.inf))
    return res.status==0
for n in range(48,58):
    print(n,'feasible' if feasible55(n) else 'IMPOSSIBLE',flush=True)
