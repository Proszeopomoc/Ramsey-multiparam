# Third order, refined: vertex types (degree, edges in neighbourhood) with the joint
# edge/triangle table of (4,5)-colourings (table45.json, K4-level pure sieve).
import sys, json, numpy as np
sys.path.insert(0,'.')
from sito_rekurencyjne import E
from scipy.optimize import milp, LinearConstraint, Bounds
from math import comb
TAB={int(m):{int(e):v for e,v in t.items()} for m,t in json.load(open('../results/table45.json')).items()}
R44m1=17; R45m1=max(TAB)
def run(n, verbose=False, H=0, even=None):
    D=[d for d in range(n) if d in TAB and n-1-d in TAB]
    var={}
    def v(key):
        if key not in var: var[key]=len(var)
        return var[key]
    for d in D:
        for k in ['p','KR','KB','NB','BR']: v((k,d))
        for e in TAB[d]: v(('q',d,e))
        for e in TAB[n-1-d]: v(('s',d,e))
    red=[];blue=[]
    for i,d1 in enumerate(D):
        for d2 in D[i:]:
            b1,b2=n-1-d1,n-1-d2
            for x in range(0,14):
                if x < max(d1,d2)-1-R44m1: continue
                w=n-d1-d2+x
                if w<H or w>R45m1: continue
                red.append((d1,d2,x)); v(('r',d1,d2,x))
            for y in range(0,14):
                if y < max(b1,b2)-1-R44m1: continue
                xr=y-(n-2-d1-d2)
                if xr<H or xr>R45m1: continue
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
        add([(('q',d,e),1) for e in TAB[d]]+[(('p',d),-1)],0,0)
        add([(('s',d,e),1) for e in TAB[b]]+[(('p',d),-1)],0,0)
        add([(('r',)+t,t[2]*ends(t,d)) for t in red if d in t[:2]]+[(('q',d,e),-2*e) for e in TAB[d]],0,0)
        add([(('b',)+t,t[2]*ends(t,d)) for t in blue if d in t[:2]]+[(('s',d,e),-2*e) for e in TAB[b]],0,0)
        # TAB[m][e] = (TRmin, TRmax, TBmin, TBmax)
        add([(('KR',d),1)]+[(('q',d,e),-TAB[d][e][0]) for e in TAB[d]],0,np.inf)
        add([(('KR',d),1)]+[(('q',d,e),-TAB[d][e][1]) for e in TAB[d]],-np.inf,0)
        add([(('NB',d),1)]+[(('q',d,e),-TAB[d][e][2]) for e in TAB[d]],0,np.inf)
        add([(('NB',d),1)]+[(('q',d,e),-TAB[d][e][3]) for e in TAB[d]],-np.inf,0)
        add([(('KB',d),1)]+[(('s',d,e),-TAB[b][e][0]) for e in TAB[b]],0,np.inf)
        add([(('KB',d),1)]+[(('s',d,e),-TAB[b][e][1]) for e in TAB[b]],-np.inf,0)
        add([(('BR',d),1)]+[(('s',d,e),-TAB[b][e][2]) for e in TAB[b]],0,np.inf)
        add([(('BR',d),1)]+[(('s',d,e),-TAB[b][e][3]) for e in TAB[b]],-np.inf,0)
        add([(('r',)+t,t[2]*(d-1-t[2])*ends(t,d)) for t in red if d in t[:2]]
            +[(('KR',d),2),(('NB',d),2),(('p',d),-2*comb(d,3))],0,0)
        add([(('b',)+t,t[2]*(b-1-t[2])*ends(t,d)) for t in blue if d in t[:2]]
            +[(('KB',d),2),(('BR',d),2),(('p',d),-2*comb(b,3))],0,0)
    add([(('KR',d),1) for d in D]+[('K4R',-4)],0,0)
    add([(('KB',d),1) for d in D]+[('K4B',-4)],0,0)
    add([(('r',)+t,t[2]) for t in red]+[('TR',-3)],0,0)
    add([(('b',)+t,t[2]) for t in blue]+[('TB',-3)],0,0)
    add([('TR',2),('TB',2)]+[(('p',d),d*(n-1-d)) for d in D],2*comb(n,3),2*comb(n,3))
    add([('TR',2*n),('K4R',-8),('K4B',8)]
        +[(('r',)+t,-t[2]*(t[0]+t[1])+2*t[2]**2) for t in red]
        +[(('b',)+t,t[2]*((n-2-t[0])-t[2])+t[2]*((n-2-t[1])-t[2])) for t in blue]
        +[(('p',d),-2*comb(n-1-d,3)) for d in D],0,0)
    add([('TB',2*n),('K4B',-8),('K4R',8)]
        +[(('b',)+t,-t[2]*((n-1-t[0])+(n-1-t[1]))+2*t[2]**2) for t in blue]
        +[(('r',)+t,t[2]*((t[0]-1)-t[2])+t[2]*((t[1]-1)-t[2])) for t in red]
        +[(('p',d),-2*comb(d,3)) for d in D],0,0)
    add([(('r',)+t,E(3,5,t[2])[0]) for t in red]+[('K4R',-6)],-np.inf,0)
    add([(('r',)+t,E(3,5,t[2])[1]) for t in red]+[('K4R',-6)],0,np.inf)
    add([(('b',)+t,E(3,5,t[2])[0]) for t in blue]+[('K4B',-6)],-np.inf,0)
    add([(('b',)+t,E(3,5,t[2])[1]) for t in blue]+[('K4B',-6)],0,np.inf)
    add([('K4R',1),('TR',-1)],-np.inf,0); add([('K4B',1),('TB',-1)],-np.inf,0)
    # adjacency laws: for a monochromatic triangle v,u1,u2: x1 + x2 - z <= deg_v
    add([(('r',)+t, t[2]*(t[0]+t[1])-4*t[2]**2) for t in red]+[('K4R',24)],0,np.inf)
    add([(('b',)+t, t[2]*((n-1-t[0])+(n-1-t[1]))-4*t[2]**2) for t in blue]+[('K4B',24)],0,np.inf)
    for c2,(ma,mb),col in (even or []):
        T=red if col=='R' else blue; key='r' if col=='R' else 'b'
        add([((key,)+t,t[2]-ma) for t in T],0,np.inf)              # sum x >= ma * E
        add([((key,)+t,t[2]-mb) for t in T],-np.inf,0)             # sum x <= mb * E
        add([((key,)+t,t[2]**2-(1+c2)*mb*t[2]) for t in T],-np.inf,0)   # sum x^2 <= (1+c^2) mb sum x
    res=milp(np.zeros(N),constraints=LinearConstraint(np.array(rows),lo,hi),
             integrality=np.ones(N),bounds=Bounds(0,np.inf),options={'time_limit':1200})
    if verbose and res.status==0:
        for kk,i in var.items():
            if res.x[i]>0.5 and kk[0] in ('p','q','s'): print(kk,round(res.x[i]))
    return {0:'feasible',2:'IMPOSSIBLE'}.get(res.status, 'undecided(%d)'%res.status)
if __name__=="__main__":
    import sys
    H=int(sys.argv[1]) if len(sys.argv)>1 else 0
    for n in range(53,41,-1):
        print('H=',H,n,run(n,H=H),flush=True)
