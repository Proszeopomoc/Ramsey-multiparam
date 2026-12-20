# Exact edge ranges of (3,5)-colourings on k points (triangle-free, independence <= 4).
# These are tiny families, fully enumerable - and therefore kernel-checkable in Lean.
import networkx as nx, itertools, sys
from networkx.algorithms.clique import find_cliques
def ok(G):
    if any(len(c)>=3 for c in find_cliques(G)): return False
    H=nx.complement(G)
    return all(len(c)<5 for c in find_cliques(H))
import subprocess
print("k  | (3,5)-colourings | edges min..max")
E35={}
for k in range(1,14):
    # use geng if available, else brute force for small k
    try:
        out=subprocess.run(['geng','-q','-t',str(k)],capture_output=True,text=True,timeout=200)
        gs=[nx.from_graph6_bytes(s.encode()) for s in out.stdout.split()]
    except Exception:
        gs=None
    if gs is None:
        if k>8: print(f"{k:2d} | (geng unavailable, skipped)"); continue
        gs=[]
        for mask in range(1<<(k*(k-1)//2)):
            G=nx.Graph(); G.add_nodes_from(range(k)); b=0
            for i in range(k):
                for j in range(i+1,k):
                    if mask>>b&1: G.add_edge(i,j)
                    b+=1
            gs.append(G)
    good=[G for G in gs if ok(G)]
    if good:
        es=[G.number_of_edges() for G in good]
        E35[k]=(min(es),max(es))
        print(f"{k:2d} | {len(good):6d}          | {min(es)}..{max(es)}")
    else:
        print(f"{k:2d} | 0               | none")
import json; json.dump(E35,open('results/e35.json','w'))
