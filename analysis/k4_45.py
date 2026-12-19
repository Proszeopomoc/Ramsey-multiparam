# K4-level pure sieve for (4,5)-colourings: adds two exact second-moment identities
#  (A) red K4 = 0:   n*TR - sum_v d_v tR(v) + sum_red x^2  = sum_v [C(b_v,2) - tB(v)]
#  (B) sum_v d_v tB(v) + sum_blue y^2 - (2n-3) TB - 4 K4B = sum_v [C(d,3) - 1/2 sum_red-ends x(d-1-x)]
#  (both verified numerically on random colourings: check_identities.py)
# and K4 bounds: 6 K4B = sum_blue k_e with k_e in E(3,4,y_e) (blue edges of the common blue
# neighbourhood, a graph with no blue K3 and no red K4); 4 K4B = sum over blue triangles of z <= 3 TB.
import sys, numpy as np
sys.path.insert(0,'.')
from sito_rekurencyjne import E
from scipy.optimize import milp, LinearConstraint, Bounds
from math import comb
def run(n, verbose=False, k4=True, objective=None, objvar=None, fix_edges=None, adj=True):
    D=[d for d in range(n) if E(3,5,d) and E(4,4,n-1-d)]
    var={}
    def v(key):
        if key not in var: var[key]=len(var)
        return var[key]
    for d in D: v(('p',d))
    red=[];blue=[]
    for i,d1 in enumerate(D):
        for d2 in D[i:]:
            b1,b2=n-1-d1,n-1-d2
            for x in range(0,5):
                if x < max(d1,d2)-9: continue
                w=n-d1-d2+x
                if w<0 or w>17: continue
                red.append((d1,d2,x)); v(('r',d1,d2,x))
            for y in range(0,9):
                if y < max(b1,b2)-9: continue
                xr=y-(n-2-d1-d2)
                if xr<0 or xr>min(d1,d2): continue
                if E(3,4,y) is None: continue
                blue.append((d1,d2,y)); v(('b',d1,d2,y))
    for k in ['TR','TB','K4B']: v(k)
    N=len(var); rows=[];lo=[];hi=[]
    def add(coefs,l,h):
        r=np.zeros(N)
        for k,c in coefs: r[var[k]]+=c
        rows.append(r); lo.append(l); hi.append(h)
    add([(('p',d),1) for d in D],n,n)
    ends=lambda t,d:(t[0]==d)+(t[1]==d)
    for d in D:
        b=n-1-d
        add([(('r',)+t,ends(t,d)) for t in red if d in t[:2]]+[(('p',d),-d)],0,0)
        add([(('b',)+t,ends(t,d)) for t in blue if d in t[:2]]+[(('p',d),-b)],0,0)
        xs=[(('r',)+t,t[2]*ends(t,d)) for t in red if d in t[:2]]
        add(xs+[(('p',d),-2*E(3,5,d)[0])],0,np.inf)
        add(xs+[(('p',d),-2*E(3,5,d)[1])],-np.inf,0)
        ys=[(('b',)+t,t[2]*ends(t,d)) for t in blue if d in t[:2]]
        add(ys+[(('p',d),-2*(comb(b,2)-E(4,4,b)[1]))],0,np.inf)
        add(ys+[(('p',d),-2*(comb(b,2)-E(4,4,b)[0]))],-np.inf,0)
    add([(('r',)+t,t[2]) for t in red]+[('TR',-3)],0,0)
    add([(('b',)+t,t[2]) for t in blue]+[('TB',-3)],0,0)
    add([('TR',2),('TB',2)]+[(('p',d),d*(n-1-d)) for d in D],2*comb(n,3),2*comb(n,3))
    if k4:
        # (A)*2 (red K4 = 0): 2n TR - sum_red x(d1+d2) + 2 sum x^2
        #        = 2 sum_v C(b,3) - sum_blue [y(b1-1-y)+y(b2-1-y)] - 8 K4B
        add([('TR',2*n),('K4B',8)]
            +[(('r',)+t, -t[2]*(t[0]+t[1])+2*t[2]**2) for t in red]
            +[(('b',)+t, t[2]*((n-2-t[0])-t[2])+t[2]*((n-2-t[1])-t[2])) for t in blue]
            +[(('p',d),-2*comb(n-1-d,3)) for d in D],0,0)
        # (B)*2: sum_blue y(d1+d2) + 2 sum y^2 - 2(2n-3) TB - 8 K4B
        #        = 2 sum_v C(d,3) - sum_red [x(d1-1-x)+x(d2-1-x)]
        add([(('b',)+t, t[2]*(t[0]+t[1])+2*t[2]**2) for t in blue]
            +[(('r',)+t, t[2]*(t[0]-1-t[2])+t[2]*(t[1]-1-t[2])) for t in red]
            +[('TB',-2*(2*n-3)),('K4B',-8)]+[(('p',d),-2*comb(d,3)) for d in D],0,0)
        add([(('b',)+t,E(3,4,t[2])[0]) for t in blue]+[('K4B',-6)],-np.inf,0)
        add([(('b',)+t,E(3,4,t[2])[1]) for t in blue]+[('K4B',-6)],0,np.inf)
        add([('K4B',4),('TB',-3)],-np.inf,0)
        if adj:
            # adjacency law (red): red triangle v,u1,u2 -> x(v,u1)+x(v,u2)-z <= d_v, z=0 (no red K4)
            #   => sum_v d_v tR(v) - 2 sum x^2 >= 0      (x2: sum_red x(d1+d2) - 4 sum x^2 >= 0)
            add([(('r',)+t, t[2]*(t[0]+t[1])-4*t[2]**2) for t in red],0,np.inf)
            # adjacency law (blue): y(v,u1)+y(v,u2)-z <= b_v  => sum b tB - 2 sum y^2 + 12 K4B >= 0
            add([(('b',)+t, t[2]*((n-1-t[0])+(n-1-t[1]))-4*t[2]**2) for t in blue]+[('K4B',24)],0,np.inf)
    if fix_edges is not None:
        add([(('p',d),d) for d in D],2*fix_edges,2*fix_edges)
    c=np.zeros(N)
    if objective is not None and objvar is None:
        for d in D: c[var[('p',d)]]=objective*d
    if objvar is not None:
        c[var[objvar]]=objective
    res=milp(c,constraints=LinearConstraint(np.array(rows),lo,hi),
             integrality=np.ones(N),bounds=Bounds(0,np.inf))
    if verbose and res.status==0:
        for k,i in var.items():
            if res.x[i]>0.5: print(k,round(res.x[i]))
    if objvar is not None:
        return None if res.status!=0 else round(objective*res.fun)
    if objective is not None:
        return None if res.status!=0 else round(objective*res.fun)//2
    return res.status==0
def edges45(m):
    lo=run(m,objective=1)
    if lo is None: return None
    return (lo, run(m,objective=-1))
def tri45(m):
    lo=run(m,objective=1,objvar='TR')
    if lo is None: return None
    return (lo, run(m,objective=-1,objvar='TR'))
def blue45(m):
    lo=run(m,objective=1,objvar='TB')
    if lo is None: return None
    return (lo, run(m,objective=-1,objvar='TB'))
if __name__=="__main__":
    for n in range(20,30):
        print(n,'feasible' if run(n) else 'IMPOSSIBLE',flush=True)
