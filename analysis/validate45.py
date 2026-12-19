# Check every constraint of the K4-level sieve on real (4,5,24) graphs (McKay data).
import sys, itertools, networkx as nx
sys.path.insert(0,'.')
from sito_rekurencyjne import E
from math import comb
def stats(G):
    n=G.number_of_nodes(); V=list(G); A={v:set(G[v]) for v in V}
    d={v:len(A[v]) for v in V}; b={v:n-1-d[v] for v in V}
    bad=[]
    for v in V:
        if not (E(3,5,d[v]) and E(4,4,b[v])): bad.append(('deg',v))
    TR=TB=K4B=0; sx=[];sy=[]
    for u,w in itertools.combinations(V,2):
        if w in A[u]:
            x=len((A[u]&A[w])-{u,w})
            if x>4 or x<max(d[u],d[w])-9 or not (0<=n-d[u]-d[w]+x<=17): bad.append(('redwin',u,w,x))
        else:
            Y=[z for z in V if z not in (u,w) and z not in A[u] and z not in A[w]]
            y=len(Y)
            if y>8 or y<max(b[u],b[w])-9: bad.append(('bluewin',u,w,y))
            k=sum(1 for p,q in itertools.combinations(Y,2) if q not in A[p])
            if not (E(3,4,y)[0]<=k<=E(3,4,y)[1]): bad.append(('k4edge',u,w,y,k))
    for v in V:
        N=list(A[v]); e=sum(1 for p,q in itertools.combinations(N,2) if q in A[p])
        if not (E(3,5,d[v])[0]<=e<=E(3,5,d[v])[1]): bad.append(('Nv',v))
        B=[z for z in V if z!=v and z not in A[v]]; eb=sum(1 for p,q in itertools.combinations(B,2) if q in A[p])
        if not (E(4,4,b[v])[0]<=eb<=E(4,4,b[v])[1]): bad.append(('Bv',v))
    return bad
lines=open('../data/r45_24.g6').read().split()
import random; random.seed(0); sample=random.sample(lines,200)
nbad=0
for L in sample:
    G=nx.from_graph6_bytes(L.encode())
    bd=stats(G)
    if bd: nbad+=1; print(bd[:3])
print("checked",len(sample),"real (4,5,24) graphs; violations in",nbad)
