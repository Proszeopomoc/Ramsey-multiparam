import sys, networkx as nx
from networkx.algorithms import isomorphism as iso
L=[l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith('n=')]
n=len(L); H=nx.complete_multipartite_graph(3,3,2)
for c in '10':
    G=nx.Graph(); G.add_nodes_from(range(n))
    G.add_edges_from((a,b) for a in range(n) for b in range(a+1,n) if L[a][b]==c)
    m=iso.GraphMatcher(G,H).subgraph_is_monomorphic()
    print('kolor',c,'krawędzi',G.number_of_edges(),'zawiera K(3,3,2):',m)
