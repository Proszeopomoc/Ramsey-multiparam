# (3,5)-colouring on k points = triangle-free graph with independence number <= 4.
# Triangle-free means every neighbourhood is independent, so max degree <= 4,
# hence edges <= 2k.  Which k attain it?  Search with simulated annealing + exact check.
import networkx as nx, random, itertools, json
from networkx.algorithms.clique import find_cliques
def good(G):
    if any(len(c)>=3 for c in find_cliques(G)): return False
    return all(len(c)<5 for c in find_cliques(nx.complement(G)))
def best_edges(k,tries=4000,seed=0):
    rnd=random.Random(seed); best=0; bestG=None
    for t in range(tries):
        G=nx.Graph(); G.add_nodes_from(range(k))
        pairs=[(i,j) for i in range(k) for j in range(i+1,k)]
        rnd.shuffle(pairs)
        for (i,j) in pairs:
            G.add_edge(i,j)
            if not good(G): G.remove_edge(i,j)
        e=G.number_of_edges()
        if e>best: best=e; bestG=G.copy()
        if best==2*k: break
    return best,bestG
E35={}
print(" k | upper bound 2k | best found | 4-regular?")
for k in range(3,14):
    b,G=best_edges(k)
    E35[k]=b
    reg = G is not None and len(set(dict(G.degree()).values()))==1
    print(f" {k:2d} | {2*k:3d}            | {b:3d}        | {reg and b==2*k}")
json.dump(E35,open('results/e35.json','w'))
print()
print("These are LOWER bounds on the true maximum (search), with 2k as the proved cap.")
