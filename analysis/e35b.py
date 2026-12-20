# Exact edge ranges of (3,5)-colourings on k points, using geng's own filters
# (triangle-free -t, and we filter independence <= 4) with streaming, not lists.
import subprocess, networkx as nx, json
from networkx.algorithms.clique import find_cliques
E35={}
for k in range(1,14):
    lo=hi=None; cnt=0
    p=subprocess.Popen(['geng','-q','-t',str(k)],stdout=subprocess.PIPE,text=True)
    for line in p.stdout:
        s=line.strip()
        if not s: continue
        G=nx.from_graph6_bytes(s.encode())
        H=nx.complement(G)
        if any(len(c)>=5 for c in find_cliques(H)): continue
        e=G.number_of_edges(); cnt+=1
        lo=e if lo is None else min(lo,e); hi=e if hi is None else max(hi,e)
    p.wait()
    if cnt: E35[k]=(lo,hi); print(f"k={k:2d}: {cnt:7d} graphs, edges {lo}..{hi}",flush=True)
    else: print(f"k={k:2d}: none",flush=True)
json.dump(E35,open('results/e35.json','w'))
