# Modular gate from the Skolem sieve, transferred to (5,5)-graphs.
# Sequence: reduce mod 48 -> 47 of 48 residue classes certified, 1 class left.
# Graph: hypothetical (5,5)-colouring on n vertices; which residues of the number of
# red edges E (and red triangles TR) survive all pure-counting constraints?
# Model: vertex level, neighbourhood edge bounds from the K4-level (4,5) table.
import json, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from math import comb
TAB={int(m):{int(e):v for e,v in t.items()} for m,t in json.load(open('results/table45.json')).items()}
E45={m:(min(t),max(t)) for m,t in TAB.items() if t}
def feasible(n, mods=()):
    ds=[d for d in range(n) if d in E45 and n-1-d in E45]
    k=len(ds); extra=len(mods)
    nv=k+3+extra                      # p_d..., TR, TB, E, quotients
    iTR,iTB,iE=k,k+1,k+2
    rows=[];lo=[];hi=[]
    def r0(): return np.zeros(nv)
    r=r0(); r[:k]=1; rows.append(r); lo.append(n); hi.append(n)
    r=r0(); r[:k]=ds; r[iE]=-2; rows.append(r); lo.append(0); hi.append(0)
    r=r0(); r[:k]=[E45[d][0] for d in ds]; r[iTR]=-3; rows.append(r); lo.append(-np.inf); hi.append(0)
    r=r0(); r[:k]=[E45[d][1] for d in ds]; r[iTR]=-3; rows.append(r); lo.append(0); hi.append(np.inf)
    r=r0(); r[:k]=[E45[n-1-d][0] for d in ds]; r[iTB]=-3; rows.append(r); lo.append(-np.inf); hi.append(0)
    r=r0(); r[:k]=[E45[n-1-d][1] for d in ds]; r[iTB]=-3; rows.append(r); lo.append(0); hi.append(np.inf)
    r=r0(); r[:k]=[d*(n-1-d) for d in ds]; r[iTR]=2; r[iTB]=2; rows.append(r); lo.append(2*comb(n,3)); hi.append(2*comb(n,3))
    for j,(var,M,res) in enumerate(mods):        # var - M*q = res
        r=r0(); r[{'E':iE,'TR':iTR}[var]]=1; r[k+3+j]=-M; rows.append(r); lo.append(res); hi.append(res)
    s=milp(np.zeros(nv),constraints=LinearConstraint(np.array(rows),lo,hi),
           integrality=np.ones(nv),bounds=Bounds(0,np.inf))
    return s.status==0
out=[]
def say(x): print(x,flush=True); out.append(x)
for n in [53,50,46,43]:
    say(f"\nn = {n}: base model feasible = {feasible(n)}")
    for M in [2,3,4,6,8,12,16,24,48]:
        alive=[r for r in range(M) if feasible(n,[('E',M,r)])]
        say(f"   E mod {M:2d}: {len(alive):2d} of {M:2d} classes survive")
    aliveT=[r for r in range(48) if feasible(n,[('TR',48,r)])]
    say(f"   TR mod 48: {len(aliveT)} of 48 classes survive")
open('results/bramka.txt','w').write("\n".join(out)+"\n")
