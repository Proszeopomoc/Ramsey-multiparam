# Corrected: build triangle-free graphs with max edges, then test independence <= 4.
import networkx as nx, random, json
from networkx.algorithms.clique import find_cliques
def alpha(G): return max(len(c) for c in find_cliques(nx.complement(G)))
def trial(k,rnd):
    G=nx.Graph(); G.add_nodes_from(range(k))
    pairs=[(i,j) for i in range(k) for j in range(i+1,k)]
    rnd.shuffle(pairs)
    for (i,j) in pairs:
        if G.degree(i)>=4 or G.degree(j)>=4: continue
        if set(G[i])&set(G[j]): continue          # keep triangle-free
        G.add_edge(i,j)
    return G
E35={}
print(" k | cap 2k | max edges found with alpha<=4 | regular")
for k in range(3,14):
    rnd=random.Random(1); best=-1; bg=None
    for t in range(6000):
        G=trial(k,rnd)
        if alpha(G)<=4:
            e=G.number_of_edges()
            if e>best: best=e; bg=G.copy()
            if best==2*k: break
    if best<0: print(f" {k:2d} | {2*k:3d}    | none found with alpha<=4")
    else:
        degs=sorted(dict(bg.degree()).values())
        E35[k]=best
        print(f" {k:2d} | {2*k:3d}    | {best:3d}                          | degrees {degs[0]}..{degs[-1]}")
json.dump(E35,open('results/e35.json','w'))
