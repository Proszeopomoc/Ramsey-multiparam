# Joint table for (4,5)-colourings on m vertices: for each red-edge count e,
# the range of red triangles and blue triangles (K4-level pure sieve).
import sys, json
sys.path.insert(0,'.')
from k4_45 import run, edges45
out={}
for m in range(17,29):
    em=edges45(m)
    if not em: continue
    tab={}
    for e in range(em[0],em[1]+1):
        a=run(m,objective=1,objvar='TR',fix_edges=e)
        if a is None: continue
        tab[e]=(a, run(m,objective=-1,objvar='TR',fix_edges=e),
                run(m,objective=1,objvar='TB',fix_edges=e), run(m,objective=-1,objvar='TB',fix_edges=e))
    out[m]=tab
    print(m,len(tab),'edge values feasible of',em,flush=True)
json.dump(out,open('../results/table45.json','w'))
