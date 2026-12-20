# Stacking: nested icosahedral shells (rotated / scaled), and the octahedron+midpoints
# figure extended the same way.  How far do these go for (5,5) and (4,5)?
import itertools, numpy as np, subprocess
P=(1+5**0.5)/2
def nrm(V):
    V=np.array(V,float); return V/np.linalg.norm(V,axis=1).max()
ico=nrm([s for a in [(0,1,P),(0,1,-P),(0,-1,P),(0,-1,-P)] for s in [a,(a[1],a[2],a[0]),(a[2],a[0],a[1])]])
octa=nrm([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])
dod=nrm(list(itertools.product((-1,1),repeat=3))+
    [s for a in [(0,1/P,P),(0,1/P,-P),(0,-1/P,P),(0,-1/P,-P)] for s in [a,(a[1],a[2],a[0]),(a[2],a[0],a[1])]])
def mids(V):
    D=[(np.linalg.norm(V[i]-V[j]),i,j) for i in range(len(V)) for j in range(i+1,len(V))]
    m=min(d for d,_,_ in D)
    return np.array([(V[i]+V[j])/2 for d,i,j in D if abs(d-m)<1e-9])
def rot(t):
    c,s=np.cos(t),np.sin(t)
    return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def dedup(V,tol=1e-7):
    out=[]
    for p in V:
        if not any(np.linalg.norm(p-q)<tol for q in out): out.append(p)
    return np.array(out)
def run(V,name,lim=6):
    inp=name.replace(' ','_')+f" {len(V)}\n"+"\n".join(f"{x:.9f} {y:.9f} {z:.9f}" for x,y,z in V)
    try:
        r=subprocess.run(['analysis/c/bryly',str(lim)],input=inp,capture_output=True,text=True,timeout=270)
        print(r.stdout.strip().replace('_',' '),flush=True)
    except subprocess.TimeoutExpired: print(f"{name}: timeout",flush=True)
sets=[("2 dwudziestosciany zagniezdzone",dedup(np.vstack([ico,ico*0.6]))),
      ("2 dwudziestosciany obrocone",dedup(np.vstack([ico,(ico*0.6)@rot(0.4).T]))),
      ("3 dwudziestosciany",dedup(np.vstack([ico,ico*0.72,ico*0.44]))),
      ("dwudziestoscian + srodek",dedup(np.vstack([ico,[[0,0,0]]]))),
      ("dwunastoscian + srodek",dedup(np.vstack([dod,[[0,0,0]]]))),
      ("2 dwunastosciany zagniezdzone",dedup(np.vstack([dod,dod*0.6]))),
      ("osmioscian+sr.kraw. + srodek",dedup(np.vstack([octa,mids(octa),[[0,0,0]]]))),
      ("2x (osmioscian+sr.kraw.)",dedup(np.vstack([octa,mids(octa),(octa*0.55),mids(octa)*0.55]))),
      ("osmioscian+sr.kraw.+sr.scian",dedup(np.vstack([octa,mids(octa),nrm([(a,b,c) for a in(-1,1) for b in(-1,1) for c in(-1,1)])*0.8]))),
     ]
for name,V in sets: run(V,name)
