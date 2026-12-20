# How efficient is gluing?  Measure points per distance class — the quantity that
# decides how far a construction can go — and look for a (5,5) beating 36.
import itertools, numpy as np, subprocess
def dedup(V,tol=1e-7):
    out=[]
    for p in V:
        if not any(np.linalg.norm(p-q)<tol for q in out): out.append(p)
    return np.array(out)
def classes(V):
    s=set()
    for i in range(len(V)):
        for j in range(i+1,len(V)): s.add(round(float(np.linalg.norm(V[i]-V[j])),6))
    return len(s)
def run(V,name,lim=6):
    inp=name.replace(' ','_')+f" {len(V)}\n"+"\n".join(f"{x:.9f} {y:.9f} {z:.9f}" for x,y,z in V)
    try:
        r=subprocess.run(['analysis/c/bryly',str(lim)],input=inp,capture_output=True,text=True,timeout=200)
        return r.stdout.strip().replace('_',' ').split('->')[-1].strip()
    except subprocess.TimeoutExpired: return "timeout"
cube=np.array(list(itertools.product((0,1),repeat=3)),float)
FCC=np.array([(i,j,k) for i in range(-2,3) for j in range(-2,3) for k in range(-2,3) if (i+j+k)%2==0],float)
BCC=np.array([(i,j,k) for i in range(-1,2) for j in range(-1,2) for k in range(-1,2)]+
             [(i+.5,j+.5,k+.5) for i in range(-1,1) for j in range(-1,1) for k in range(-1,1)],float)
sets=[]
for a in range(1,5):
  for b in range(a,5):
    for c in range(b,5):
      if a*b*c>27 or (a,b,c)==(1,1,1): continue
      V=dedup(np.vstack([cube+np.array(s,float) for s in itertools.product(range(a),range(b),range(c))]))
      sets.append((f"szesciany {a}x{b}x{c}",V))
sets.append(("FCC promien 2", dedup(FCC[np.linalg.norm(FCC,axis=1)<=2.9])))
sets.append(("FCC promien 1.5", dedup(FCC[np.linalg.norm(FCC,axis=1)<=2.1])))
sets.append(("BCC 3x3x3", dedup(BCC)))
print("point set              | points | classes | pts/class | best colouring")
res=[]
for name,V in sets:
    k=classes(V)
    if len(V)>70 or k>21: 
        print(f"{name:22s} | {len(V):6d} | {k:7d} | {len(V)/k:9.2f} | (too many classes)"); continue
    r=run(V,name)
    print(f"{name:22s} | {len(V):6d} | {k:7d} | {len(V)/k:9.2f} | {r}",flush=True)
    res.append((len(V)/k,name,len(V),k,r))
print("\nbest points per distance class:")
for e in sorted(res,reverse=True)[:5]: print(f"  {e[1]:22s} {e[0]:.2f} ({e[2]} points, {e[3]} classes) -> {e[4]}")
