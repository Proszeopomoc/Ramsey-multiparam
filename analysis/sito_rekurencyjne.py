# Recursive pure edge-count bounds (Graver–Yackel style), integer-aware via MILP.
# E(s,t,m) = [min,max] red edges of a red/blue colouring of K_m with no red K_s, no blue K_t.
import numpy as np, functools, sys
from scipy.optimize import milp, LinearConstraint, Bounds
from math import comb
@functools.lru_cache(None)
def E(s,t,m):
    if m==0: return (0,0)
    if s==1 or t==1: return None
    if s==2: return (0,0) if m<t else None
    if t==2: return (comb(m,2),comb(m,2)) if m<s else None
    ds=[d for d in range(m) if E(s-1,t,d) is not None and E(s,t-1,m-1-d) is not None]
    if not ds: return None
    # variables: p_d (len ds), TR, TB, Ehalf(E)
    k=len(ds); nv=k+3; iTR,iTB,iE=k,k+1,k+2
    rows=[];lo=[];hi=[]
    def row(): return np.zeros(nv)
    r=row(); r[:k]=1; rows.append(r); lo.append(m); hi.append(m)
    r=row(); r[:k]=ds; r[iE]=-2; rows.append(r); lo.append(0); hi.append(0)
    # 3TR between sum p_d Emin(s-1,t,d) and Emax
    r=row(); r[:k]=[E(s-1,t,d)[0] for d in ds]; r[iTR]=-3; rows.append(r); lo.append(-np.inf); hi.append(0)
    r=row(); r[:k]=[E(s-1,t,d)[1] for d in ds]; r[iTR]=-3; rows.append(r); lo.append(0); hi.append(np.inf)
    # blue nbhd of size b: blue edges = C(b,2)-red edges of (s,t-1,b)
    bmin=[comb(m-1-d,2)-E(s,t-1,m-1-d)[1] for d in ds]
    bmax=[comb(m-1-d,2)-E(s,t-1,m-1-d)[0] for d in ds]
    r=row(); r[:k]=bmin; r[iTB]=-3; rows.append(r); lo.append(-np.inf); hi.append(0)
    r=row(); r[:k]=bmax; r[iTB]=-3; rows.append(r); lo.append(0); hi.append(np.inf)
    # Goodman: 2TR+2TB + sum p_d d(m-1-d) = 2C(m,3)
    r=row(); r[:k]=[d*(m-1-d) for d in ds]; r[iTR]=2; r[iTB]=2; rows.append(r); lo.append(2*comb(m,3)); hi.append(2*comb(m,3))
    A=np.array(rows); cons=LinearConstraint(A,lo,hi)
    integ=np.ones(nv); bnds=Bounds(np.zeros(nv),np.full(nv,np.inf))
    c=np.zeros(nv); c[iE]=1
    a=milp(c,constraints=cons,integrality=integ,bounds=bnds)
    if a.status!=0: return None
    b=milp(-c,constraints=cons,integrality=integ,bounds=bnds)
    return (round(a.fun), round(-b.fun))
def R(s,t):
    m=1
    while E(s,t,m) is not None: m+=1
    return m
if __name__=="__main__":
  for (s,t) in [(3,3),(3,4),(3,5),(3,6),(4,4),(4,5),(3,7),(4,6),(5,5)]:
    print((s,t),'pure bound R <=',R(s,t), flush=True)
