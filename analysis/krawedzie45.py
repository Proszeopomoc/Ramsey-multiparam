# Edge-level pure sieve for (4,5)-colourings on n vertices.
# Types: vertex classes by red degree d; red edges by (d1,d2,x) x = common red nbrs;
# blue edges by (d1,d2,y) y = common blue nbrs. All bounds below are proved windows.
import sys, numpy as np
sys.path.insert(0,'.')
from sito_rekurencyjne import E
from scipy.optimize import milp, LinearConstraint, Bounds
from math import comb
def run(n, verbose=False):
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
            for x in range(0,5):              # x <= R(2,5)-1 = 4
                if x < max(d1,d2)-9: continue # blue deg inside red nbhd <= R(3,4)-1 = 8
                w=n-d1-d2+x                   # common blue nbrs of the red edge
                if w<0 or w>17: continue      # (4,4)-window
                red.append((d1,d2,x)); v(('r',d1,d2,x))
            for y in range(0,9):              # y <= R(4,3)-1 = 8
                if y < max(b1,b2)-9: continue # red deg inside blue nbhd <= 8
                xr=y-(n-2-d1-d2)              # common red nbrs of the blue edge
                if xr<0 or xr>min(d1,d2): continue
                blue.append((d1,d2,y)); v(('b',d1,d2,y))
    v('TR'); v('TB')
    N=len(var); rows=[];lo=[];hi=[]
    def add(coefs,l,h):
        r=np.zeros(N)
        for k,c in coefs: r[var[k]]+=c
        rows.append(r); lo.append(l); hi.append(h)
    add([(('p',d),1) for d in D],n,n)
    for d in D:
        b=n-1-d
        ends=[(('r',)+t, (t[0]==d)+(t[1]==d)) for t in red if d in t[:2]]
        add(ends+[(('p',d),-d)],0,0)
        bends=[(('b',)+t, (t[0]==d)+(t[1]==d)) for t in blue if d in t[:2]]
        add(bends+[(('p',d),-b)],0,0)
        # sum of x at class-d ends = sum 2 e(N_v)
        xs=[(('r',)+t, t[2]*((t[0]==d)+(t[1]==d))) for t in red if d in t[:2]]
        add(xs+[(('p',d),-2*E(3,5,d)[0])],0,np.inf)
        add(xs+[(('p',d),-2*E(3,5,d)[1])],-np.inf,0)
        ys=[(('b',)+t, t[2]*((t[0]==d)+(t[1]==d))) for t in blue if d in t[:2]]
        add(ys+[(('p',d),-2*(comb(b,2)-E(4,4,b)[1]))],0,np.inf)
        add(ys+[(('p',d),-2*(comb(b,2)-E(4,4,b)[0]))],-np.inf,0)
    add([(('r',)+t,t[2]) for t in red]+[('TR',-3)],0,0)
    add([(('b',)+t,t[2]) for t in blue]+[('TB',-3)],0,0)
    add([('TR',2),('TB',2)]+[(('p',d),d*(n-1-d)) for d in D],2*comb(n,3),2*comb(n,3))
    res=milp(np.zeros(N),constraints=LinearConstraint(np.array(rows),lo,hi),
             integrality=np.ones(N),bounds=Bounds(0,np.inf))
    if verbose and res.status==0:
        for k,i in var.items():
            if res.x[i]>0.5: print(k,round(res.x[i]))
    return res.status==0
for n in range(24,30):
    print(n,'feasible' if run(n) else 'IMPOSSIBLE',flush=True)
