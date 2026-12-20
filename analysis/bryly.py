# Build point sets like blocks: regular solids, their edge midpoints, face centres,
# nested copies.  Then colour pairs by distance and search all splits (bryly.c).
import itertools, subprocess, numpy as np
P=(1+5**0.5)/2
def norm(V): 
    V=np.array(V,float); return V/np.linalg.norm(V,axis=1).max()
tet=norm([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])
cube=norm(list(itertools.product((-1,1),repeat=3)))
octa=norm([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])
ico=norm([s for a in [(0,1,P),(0,1,-P),(0,-1,P),(0,-1,-P)] for s in [a,(a[1],a[2],a[0]),(a[2],a[0],a[1])]])
dod=norm(list(itertools.product((-1,1),repeat=3))+
    [s for a in [(0,1/P,P),(0,1/P,-P),(0,-1/P,P),(0,-1/P,-P)] for s in [a,(a[1],a[2],a[0]),(a[2],a[0],a[1])]])
def edges(V,tol=1e-6):
    D=[(np.linalg.norm(V[i]-V[j]),i,j) for i in range(len(V)) for j in range(i+1,len(V))]
    m=min(d for d,_,_ in D); return [(i,j) for d,i,j in D if abs(d-m)<1e-6+tol*m]
def mids(V): return np.array([(V[i]+V[j])/2 for i,j in edges(V)])
def stack(*A): return np.vstack([a for a in A if len(a)])
def dedup(V,tol=1e-6):
    out=[]
    for p in V:
        if not any(np.linalg.norm(p-q)<tol for q in out): out.append(p)
    return np.array(out)
sets=[
 ("czworoscian 4 rogi",tet),
 ("szescian 8 rogow",cube),
 ("osmioscian 6",octa),
 ("dwunastoscian 20",dod),
 ("dwudziestoscian 12",ico),
 ("szescian + srodek",stack(cube,[[0,0,0]])),
 ("czworoscian + srodki krawedzi (6)",stack(tet,mids(tet))),
 ("osmioscian + srodki krawedzi",stack(octa,mids(octa))),
 ("szescian + srodki krawedzi (12)",stack(cube,mids(cube))),
 ("szescian + srodki krawedzi + srodek",stack(cube,mids(cube),[[0,0,0]])),
 ("szescian + szescian 2x mniejszy",dedup(stack(cube,cube*0.5))),
 ("szescian + osmioscian",dedup(stack(cube,octa))),
 ("szescian + osmioscian + srodek",dedup(stack(cube,octa,[[0,0,0]]))),
 ("dwudziestoscian + dwunastoscian",dedup(stack(ico,dod))),
 ("dwudziestoscian + srodki krawedzi",dedup(stack(ico,mids(ico)))),
 ("2 szesciany obrocone (16)",dedup(stack(cube,cube[:, [1,2,0]]*0.7))),
]
for name,V in sets:
    inp=name.replace(" ","_")+f" {len(V)}\n"+"\n".join(f"{x:.9f} {y:.9f} {z:.9f}" for x,y,z in V)
    r=subprocess.run(['analysis/c/bryly','6'],input=inp,capture_output=True,text=True,timeout=280)
    print(r.stdout.strip().replace('_',' '),flush=True)
