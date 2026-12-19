"""Edge window check on the known R(5,5) graphs (McKay's r55_42some.g6, both colours).
Proven bound (Lean, Recursion.lean): a red edge has < R(3,5) common red neighbours.
Observation: every known graph reaches the bound 13, and every such neighbourhood is the
unique (3,5,13)-graph, the circulant C13(1,5) (cubic residues mod 13)."""
import numpy as np, networkx as nx, json
L=open('data/r55_42some.g6').read().split()
C13=nx.circulant_graph(13,[1,5]); out=dict(graphs=len(L),edges_13=0,iso_C13=0,graphs_with_13=0,min_common=99,max_common=0)
for l in L:
    A=nx.to_numpy_array(nx.from_graph6_bytes(l.encode()),nodelist=range(42)).astype(int); ok=False
    for M in (A,1-np.eye(42,dtype=int)-A):
        C=(M@M)*M; v=C[M==1]; out['min_common']=min(out['min_common'],int(v.min())); out['max_common']=max(out['max_common'],int(v.max()))
        for u,w in zip(*np.nonzero(np.triu(C==13))):
            S=[x for x in range(42) if M[u,x] and M[w,x]]; out['edges_13']+=1
            if nx.is_isomorphic(nx.from_numpy_array(M[np.ix_(S,S)]),C13): out['iso_C13']+=1; ok=True
    out['graphs_with_13']+=ok
json.dump(out,open('results/okno_krawedzi.json','w'),indent=1); print(out)
