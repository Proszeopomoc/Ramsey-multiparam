# Is the icosahedron's colouring part of a real critical graph? And how does the
# (4,5) figure compare with the true record graph on 24 points?
import numpy as np, networkx as nx, itertools, random
P=(1+5**0.5)/2
def nrm(V):
    V=np.array(V,float); return V/np.linalg.norm(V,axis=1).max()
ico=nrm([s for a in [(0,1,P),(0,1,-P),(0,-1,P),(0,-1,-P)] for s in [a,(a[1],a[2],a[0]),(a[2],a[0],a[1])]])
octa=nrm([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])
def mids(V):
    D=[(np.linalg.norm(V[i]-V[j]),i,j) for i in range(len(V)) for j in range(i+1,len(V))]
    m=min(d for d,_,_ in D); return np.array([(V[i]+V[j])/2 for d,i,j in D if abs(d-m)<1e-9])
def dgraph(V,red):
    n=len(V); G=nx.Graph(); G.add_nodes_from(range(n))
    for i in range(n):
        for j in range(i+1,n):
            if round(float(np.linalg.norm(V[i]-V[j])),6) in red: G.add_edge(i,j)
    return G
G12=dgraph(ico,{1.051462})
print("Icosahedron edge graph: 5-regular on 12 vertices")
print("  is it an induced subgraph of a real (4,4,17) graph (Paley 17)?")
p17=nx.Graph([(i,j) for i in range(17) for j in range(i+1,17) if (j-i)%17 in {1,2,4,8,9,13,15,16}])
from networkx.algorithms import isomorphism
found=False
for S in itertools.combinations(range(17),12):
    if isomorphism.GraphMatcher(p17.subgraph(S),G12).is_isomorphic(): found=True; break
print("   ->", "YES, Paley17 contains it" if found else "NO, Paley17 contains no icosahedron")
V18=np.vstack([octa,mids(octa)])
G18=dgraph(V18,{0.707107,1.414214})
print(f"\n(4,5) figure: octahedron + edge midpoints, 18 points, red = two distance classes")
print(f"  red degrees: {sorted(dict(G18.degree()).values())}")
print(f"  is it an induced subgraph of a real (4,5,24) graph?")
L=open('data/r45_24.g6').read().split(); random.seed(0)
hit=0
for s in random.sample(L,30):
    H=nx.from_graph6_bytes(s.encode())
    gm=isomorphism.GraphMatcher(H,G18)
    if gm.subgraph_is_isomorphic(): hit+=1
print(f"   -> found as a subgraph in {hit} of 30 sampled (4,5,24) graphs")
