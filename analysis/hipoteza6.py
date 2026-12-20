# Experiment: assume every unknown Ramsey number equals its best known LOWER bound
# (Radziszowski survey, rev. 18, 2026 = the "lowest possible" table), and run the
# pure counting sieve (Goodman + neighbourhood edge bounds + integrality) for R(6,t).
# Question: is the hypothetical table self-consistent, and what must a (6,t)-graph on
# L-1 vertices look like?
import numpy as np, functools, json
from scipy.optimize import milp, LinearConstraint, Bounds
from math import comb
L={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(3,10):40,
   (4,4):18,(4,5):25,(4,6):36,(4,7):49,(4,8):59,(4,9):73,
   (5,5):43,(5,6):59,(5,7):80,(5,8):101,(5,9):133,
   (6,6):102,(6,7):115,(6,8):134,(6,9):183}
known_exact={(3,3),(3,4),(3,5),(3,6),(3,7),(3,8),(3,9),(4,4),(4,5)}
def Rcap(s,t):
    a,b=min(s,t),max(s,t)
    if a==1: return 1
    if a==2: return b
    return L.get((a,b))
@functools.lru_cache(None)
def E(s,t,m):
    if m==0: return (0,0)
    if s==1 or t==1: return None
    if s==2: return (0,0) if m<t else None
    if t==2: return (comb(m,2),comb(m,2)) if m<s else None
    cap=Rcap(s,t)
    if cap is not None and m>=cap: return None          # hypothesis (or known value)
    ds=[d for d in range(m) if E(s-1,t,d) is not None and E(s,t-1,m-1-d) is not None]
    if not ds: return None
    k=len(ds); nv=k+3; iTR,iTB,iE=k,k+1,k+2
    rows=[];lo=[];hi=[]
    def row(): return np.zeros(nv)
    r=row(); r[:k]=1; rows.append(r); lo.append(m); hi.append(m)
    r=row(); r[:k]=ds; r[iE]=-2; rows.append(r); lo.append(0); hi.append(0)
    r=row(); r[:k]=[E(s-1,t,d)[0] for d in ds]; r[iTR]=-3; rows.append(r); lo.append(-np.inf); hi.append(0)
    r=row(); r[:k]=[E(s-1,t,d)[1] for d in ds]; r[iTR]=-3; rows.append(r); lo.append(0); hi.append(np.inf)
    r=row(); r[:k]=[comb(m-1-d,2)-E(s,t-1,m-1-d)[1] for d in ds]; r[iTB]=-3; rows.append(r); lo.append(-np.inf); hi.append(0)
    r=row(); r[:k]=[comb(m-1-d,2)-E(s,t-1,m-1-d)[0] for d in ds]; r[iTB]=-3; rows.append(r); lo.append(0); hi.append(np.inf)
    r=row(); r[:k]=[d*(m-1-d) for d in ds]; r[iTR]=2; r[iTB]=2; rows.append(r); lo.append(2*comb(m,3)); hi.append(2*comb(m,3))
    A=np.array(rows); cons=LinearConstraint(A,lo,hi); integ=np.ones(nv); bnds=Bounds(0,np.inf)
    c=np.zeros(nv); c[iE]=1
    a=milp(c,constraints=cons,integrality=integ,bounds=bnds)
    if a.status!=0: return None
    b=milp(-c,constraints=cons,integrality=integ,bounds=bnds)
    return (round(a.fun), round(-b.fun))
def degrees(s,t,m):
    return [d for d in range(m) if E(s-1,t,d) is not None and E(s,t-1,m-1-d) is not None]
out={}
for t in [1,2,3,4,5,6,7,8,9]:
    s=6; cap=Rcap(s,t); m=cap-1
    e=E(s,t,m); ds=degrees(s,t,m) if e else []
    # first m at which the sieve itself (with the hypothetical neighbour caps) would forbid
    status='consistent' if e else 'INCONSISTENT'
    info=dict(assumed_R=cap, graph_size=m, status=status)
    if e and ds:
        info.update(red_degree=(ds[0],ds[-1]), red_edges=e, density=(round(e[0]/comb(m,2),3),round(e[1]/comb(m,2),3)) if m>1 else None,
                    degree_window_used=f"{len(ds)} of {m} possible values")
        # slack: does the sieve also allow one more vertex if the cap were lifted for (6,t) only?
    out[f"R(6,{t})"]=info
    print(f"R(6,{t}) assumed = {cap}: graph on {m} vertices -> {status}", 
          (f"| red degrees {ds[0]}..{ds[-1]} | red edges {e[0]}..{e[1]} of {comb(m,2)}" if e and ds else "(trivial)"), flush=True)
json.dump(out,open('../results/hipoteza6.json','w'),indent=1)
