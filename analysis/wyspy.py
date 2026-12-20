# Czy katalog K42 jest spojny przy ruchach <= d zmian krawedzi? (skladowe = "wyspy")
import sys, collections
sys.path.insert(0,'analysis')
from pierwsze_grafy import g6
from pynauty import Graph, certificate
L=[l.strip() for l in open('data/r55_42some.g6') if l.strip()]
n=42
def cert(A): return certificate(Graph(n,adjacency_dict={v:[u for u in range(n) if A[v][u]] for v in range(n)}))
def comp(A): return [[0 if i==j else 1-A[i][j] for j in range(n)] for i in range(n)]
G=[g6(l) for l in L]; idx={}
for k,A in enumerate(G): idx[cert(A)]=k; idx[cert(comp(A))]=k
par=list(range(len(G)))
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
dist=collections.Counter()
for line in open(sys.argv[1]):
    p=line.split(); k=int(p[0]); A=[r[:] for r in G[k]]
    for e in p[1:]:
        a,b=map(int,e.split('-')); A[a][b]=A[b][a]=1-A[a][b]
    t=idx[cert(A)]
    if t!=k: par[f(k)]=f(t); dist[len(p)-1]+=1
comps=collections.Counter(f(x) for x in range(len(G)))
print("polaczen miedzy roznymi klasami wg liczby ruchow:",dict(sorted(dist.items())))
print("wyspy (skladowe) przy <=6 ruchach: liczba",len(comps),"rozmiary",sorted(comps.values(),reverse=True))
from pynauty import autgrp
groups=collections.defaultdict(list)
for x in range(len(G)): groups[f(x)].append(x)
for r,mem in sorted(groups.items(),key=lambda kv:-len(kv[1])):
    auts=collections.Counter()
    for x in mem:
        A=G[x]; g=autgrp(Graph(n,adjacency_dict={v:[u for u in range(n) if A[v][u]] for v in range(n)}))
        auts[round(g[1]*10**g[2])]+=1
    print(f"  wyspa {len(mem):4} klas: |Aut| = {dict(sorted(auts.items()))}"+("  <- zawiera Delta=2 (linie 42/256)" if 41 in mem or 255 in mem else ""))
