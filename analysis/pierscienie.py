# "Rings" (orbits) around a centre vertex in Ramsey-critical graphs.
# Orbit rings: orbits of the stabiliser of v in Aut(G) (pynauty).
# For each ring: size, colour to the centre, red density inside the ring.
import sys, itertools, collections, random, networkx as nx
from pynauty import Graph as NG, autgrp
def orbit_rings(G, v):
    n=G.number_of_nodes(); idx={u:i for i,u in enumerate(G)}
    g=NG(n, adjacency_dict={idx[u]:[idx[w] for w in G[u]] for u in G},
         vertex_coloring=[{idx[v]},set(range(n))-{idx[v]}])
    gens,order,_,orbits,_=autgrp(g)
    inv={i:u for u,i in idx.items()}
    rings=collections.defaultdict(list)
    for i,o in enumerate(orbits):
        if inv[i]!=v: rings[o].append(inv[i])
    return list(rings.values()), order
def describe(G, v):
    rings,order=orbit_rings(G,v)
    out=[]
    for R in rings:
        col='R' if R[0] in G[v] else 'B'
        m=len(R); e=sum(1 for a,b in itertools.combinations(R,2) if G.has_edge(a,b))
        dens=e/(m*(m-1)/2) if m>1 else None
        out.append((col,m,dens))
    out.sort(key=lambda t:(t[0],-t[1]))
    return out, order
def circ(n,S): return nx.Graph([(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%n in S or (i-j)%n in S])
fam={'C5 (3,3)':circ(5,{1}),'C8(1,4) (3,4)':circ(8,{1,4}),'C13(1,5) (3,5)':circ(13,{1,5,8,12}),
     'Paley17 (4,4)':circ(17,{1,2,4,8,9,13,15,16})}
for name,G in fam.items():
    d,o=describe(G,0)
    print(f"{name}: |Aut_v|={o:.0f}  rings:",[(c,m,None if x is None else round(x,2)) for c,m,x in d])
def load(f,k):
    L=open(f).read().split(); random.seed(0)
    return [nx.from_graph6_bytes(s.encode()) for s in random.sample(L,min(k,len(L)))]
for f,name in [('data/r45_24.g6','(4,5,24)'),('data/r55_42some.g6','(5,5,42)')]:
    Gs=load(f,300); cnt=collections.Counter(); sym=0
    for G in Gs:
        _,order=orbit_rings(G,0)
        ords=[orbit_rings(G,v)[1] for v in G]
        if max(ords)>1: sym+=1
        cnt[max(ords)]+=1
    print(f"{name}: {len(Gs)} graphs, with nontrivial vertex stabiliser: {sym}; largest |Aut_v| distribution:",dict(sorted(cnt.items())))
