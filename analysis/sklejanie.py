# The user's idea: glue identical blocks face to face; shared corners merge and vanish,
# so the point count grows slower than k*n and the distance classes may stay few.
# Test: build glued point sets, colour by distance, search all red/blue splits.
import itertools, numpy as np, subprocess
def dedup(V,tol=1e-7):
    out=[]
    for p in V:
        if not any(np.linalg.norm(p-q)<tol for q in out): out.append(p)
    return np.array(out)
def run(V,name,lim=6):
    inp=name.replace(' ','_')+f" {len(V)}\n"+"\n".join(f"{x:.9f} {y:.9f} {z:.9f}" for x,y,z in V)
    try:
        r=subprocess.run(['analysis/c/bryly',str(lim)],input=inp,capture_output=True,text=True,timeout=250)
        print(r.stdout.strip().replace('_',' '),flush=True)
    except subprocess.TimeoutExpired: print(f"{name}: timeout",flush=True)
cube=np.array(list(itertools.product((0,1),repeat=3)),float)
print("Gluing cubes (8 corners each). Shared corners merge, so the count is NOT 8k:\n")
for name,shifts in [
    ("1 szescian",            [(0,0,0)]),
    ("2 sklejone (1x2x1)",    [(0,0,0),(1,0,0)]),
    ("4 sklejone (2x2x1)",    [(0,0,0),(1,0,0),(0,1,0),(1,1,0)]),
    ("4 w linii (1x4x1)",     [(0,i,0) for i in range(4)]),
    ("8 sklejonych (2x2x2)",  list(itertools.product((0,1),repeat=3))),
    ("4 wokol osi (krzyz)",   [(0,0,0),(1,0,0),(0,1,0),(0,0,1)]),
]:
    V=dedup(np.vstack([cube+np.array(s,float) for s in shifts]))
    print(f"  {name:22s}: {len(shifts)} blocks x 8 corners = {8*len(shifts)}, after merging {len(V)} points")
    run(V,name)
    print()
