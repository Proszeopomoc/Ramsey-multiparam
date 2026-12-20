# Four axes from zero, all at the same angle: the tetrahedral directions
# (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1).  Zero is equidistant from all four.
# Build point sets as small integer combinations along these axes (= FCC lattice),
# colour by distance, and ask which Ramsey pairs appear as the count grows.
import itertools, numpy as np, subprocess
AX=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],float)
def shell(r):      # all points sum a_i * AX_i with sum|a_i| <= r, a_i integers
    pts=set()
    for a in itertools.product(range(-r,r+1),repeat=4):
        if sum(abs(x) for x in a)<=r:
            p=tuple(np.round(sum(a[i]*AX[i] for i in range(4)),9))
            pts.add(p)
    return np.array(sorted(pts))
def run(V,name,lim=6):
    inp=name.replace(' ','_')+f" {len(V)}\n"+"\n".join(f"{x:.9f} {y:.9f} {z:.9f}" for x,y,z in V)
    try:
        r=subprocess.run(['analysis/c/bryly',str(lim)],input=inp,capture_output=True,text=True,timeout=270)
        print(r.stdout.strip().replace('_',' '),flush=True)
    except subprocess.TimeoutExpired: print(f"{name}: timeout",flush=True)
for r in [1,2]:
    V=shell(r); run(V,f"4 osie, promien {r}")
# the 4 axis endpoints alone, then adding points step by step
base=AX.copy()
run(base,"4 konce osi (czworoscian)")
run(np.vstack([base,[[0,0,0]]]),"4 osie + zero (5 punktow)")
run(np.vstack([base,-base]),"8 koncow (4 osie w obie strony)")
run(np.vstack([base,-base,[[0,0,0]]]),"8 koncow + zero (9)")
run(np.vstack([base,base*2]),"4 osie po 2 punkty (8)")
run(np.vstack([base,base*2,[[0,0,0]]]),"4 osie po 2 + zero (9)")
run(np.vstack([base,base*2,base*3]),"4 osie po 3 punkty (12)")
run(np.vstack([base,base*2,base*3,[[0,0,0]]]),"4 osie po 3 + zero (13)")
