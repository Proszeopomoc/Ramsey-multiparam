# Third order: edge-level + K4 identities for (5,5)-colourings, with neighbourhood
# bounds (edges AND triangles) taken from the K4-level (4,5) sieve.
import sys, json, numpy as np
sys.path.insert(0,'.')
from k4_45 import edges45, tri45, blue45
from sito_rekurencyjne import E
from scipy.optimize import milp, LinearConstraint, Bounds
from math import comb
E45={};T45={};B45={}
for m in range(0,30):
    e=edges45(m)
    if e: E45[m]=e; T45[m]=tri45(m); B45[m]=blue45(m)
print("B45",{m:B45[m] for m in range(22,29)})
print("E45",{m:E45[m] for m in range(22,29)}); print("T45",{m:T45[m] for m in range(22,29)},flush=True)
R44m1=17; R45m1=max(E45)          # R(4,4)-1, pure R(4,5)-1 = 28
def run(n):
    D=[d for d in range(n) if d in E45 and n-1-d in E45]
    var={}
    def v(key):
        if key not in var: var[key]=len(var)
        return var[key]
    for d in D: v(('p',d)); v(('KR',d)); v(('KB',d)); v(('NB',d)); v(('BR',d))
    red=[];blue=[]
    for i,d1 in enumerate(D):
        for d2 in D[i:]:
            b1,b2=n-1-d1,n-1-d2
            for x in range(0,14):                      # common red nbhd is (3,5): x <= 13
                if x < max(d1,d2)-1-R44m1: continue    # blue deg inside N_u <= 17
                w=n-d1-d2+x
                if w<0 or w>R45m1: continue            # common blue nbhd of red edge: (5,4) -> <= 28
                if w < max(b1,b2)-1-R44m1 and False: pass
                red.append((d1,d2,x)); v(('r',d1,d2,x))
            for y in range(0,14):
                if y < max(b1,b2)-1-R44m1: continue
                xr=y-(n-2-d1-d2)
                if xr<0 or xr>R45m1: continue
                blue.append((d1,d2,y)); v(('b',d1,d2,y))
    for k in ['TR','TB','K4R','K4B']: v(k)
    N=len(var); rows=[];lo=[];hi=[]
    def add(coefs,l,h):
        r=np.zeros(N)
        for k,c in coefs: r[var[k]]+=c
        rows.append(r); lo.append(l); hi.append(h)
    ends=lambda t,d:(t[0]==d)+(t[1]==d)
    add([(('p',d),1) for d in D],n,n)
    for d in D:
        b=n-1-d
        add([(('r',)+t,ends(t,d)) for t in red if d in t[:2]]+[(('p',d),-d)],0,0)
        add([(('b',)+t,ends(t,d)) for t in blue if d in t[:2]]+[(('p',d),-b)],0,0)
        xs=[(('r',)+t,t[2]*ends(t,d)) for t in red if d in t[:2]]
        add(xs+[(('p',d),-2*E45[d][0])],0,np.inf); add(xs+[(('p',d),-2*E45[d][1])],-np.inf,0)
        ys=[(('b',)+t,t[2]*ends(t,d)) for t in blue if d in t[:2]]
        add(ys+[(('p',d),-2*E45[b][0])],0,np.inf); add(ys+[(('p',d),-2*E45[b][1])],-np.inf,0)
        # red K4 at class-d vertices = red triangles inside their (4,5) red nbhds
        add([(('KR',d),1),(('p',d),-T45[d][0])],0,np.inf); add([(('KR',d),1),(('p',d),-T45[d][1])],-np.inf,0)
        add([(('KB',d),1),(('p',d),-T45[b][0])],0,np.inf); add([(('KB',d),1),(('p',d),-T45[b][1])],-np.inf,0)
        # Goodman inside the red nbhd N_v and inside the blue nbhd B_v (per class)
        add([(('r',)+t,t[2]*(d-1-t[2])*ends(t,d)) for t in red if d in t[:2]]
            +[(('KR',d),2),(('NB',d),2),(('p',d),-2*comb(d,3))],0,0)
        add([(('NB',d),1),(('p',d),-B45[d][0])],0,np.inf); add([(('NB',d),1),(('p',d),-B45[d][1])],-np.inf,0)
        add([(('b',)+t,t[2]*(b-1-t[2])*ends(t,d)) for t in blue if d in t[:2]]
            +[(('KB',d),2),(('BR',d),2),(('p',d),-2*comb(b,3))],0,0)
        add([(('BR',d),1),(('p',d),-B45[b][0])],0,np.inf); add([(('BR',d),1),(('p',d),-B45[b][1])],-np.inf,0)
    add([(('KR',d),1) for d in D]+[('K4R',-4)],0,0)
    add([(('KB',d),1) for d in D]+[('K4B',-4)],0,0)
    add([(('r',)+t,t[2]) for t in red]+[('TR',-3)],0,0)
    add([(('b',)+t,t[2]) for t in blue]+[('TB',-3)],0,0)
    add([('TR',2),('TB',2)]+[(('p',d),d*(n-1-d)) for d in D],2*comb(n,3),2*comb(n,3))
    # identity A (general): n TR - sum d tR + sum x^2 - 4K4R = sum C(b,3) - 1/2 sum_blue ends y(b-1-y) - 4K4B   (x2)
    add([('TR',2*n),('K4R',-8),('K4B',8)]
        +[(('r',)+t,-t[2]*(t[0]+t[1])+2*t[2]**2) for t in red]
        +[(('b',)+t,t[2]*((n-2-t[0])-t[2])+t[2]*((n-2-t[1])-t[2])) for t in blue]
        +[(('p',d),-2*comb(n-1-d,3)) for d in D],0,0)
    # identity A with colours swapped
    add([('TB',2*n),('K4B',-8),('K4R',8)]
        +[(('b',)+t,-t[2]*((n-1-t[0])+(n-1-t[1]))+2*t[2]**2) for t in blue]
        +[(('r',)+t,t[2]*((t[0]-1)-t[2])+t[2]*((t[1]-1)-t[2])) for t in red]
        +[(('p',d),-2*comb(d,3)) for d in D],0,0)
    # 6 K4R = sum over red edges of red edges inside common red nbhd ((3,5)-graph on x vertices)
    add([(('r',)+t,E(3,5,t[2])[0]) for t in red]+[('K4R',-6)],-np.inf,0)
    add([(('r',)+t,E(3,5,t[2])[1]) for t in red]+[('K4R',-6)],0,np.inf)
    add([(('b',)+t,E(3,5,t[2])[0]) for t in blue]+[('K4B',-6)],-np.inf,0)
    add([(('b',)+t,E(3,5,t[2])[1]) for t in blue]+[('K4B',-6)],0,np.inf)
    add([('K4R',1),('TR',-1)],-np.inf,0); add([('K4B',1),('TB',-1)],-np.inf,0)   # z <= 4 per triangle
    res=milp(np.zeros(N),constraints=LinearConstraint(np.array(rows),lo,hi),
             integrality=np.ones(N),bounds=Bounds(0,np.inf))
    return res.status==0
if __name__=="__main__":
    for n in range(42,55):
        print(n,'feasible' if run(n) else 'IMPOSSIBLE',flush=True)
