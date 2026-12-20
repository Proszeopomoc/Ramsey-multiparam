# Laczy ruchy z silnika (z chmury d<=6 dla wszystkich + z PC dla malych wysp przy wiekszym d) i liczy wyspy (3,7).
import sys, collections
sys.path.insert(0,'analysis')
from pierwsze_grafy import g6
from pynauty import Graph, certificate, autgrp
L=[l.strip() for l in open('data/r37_22.g6') if l.strip()]; G=[g6(l) for l in L]; n=22
cert=lambda A: certificate(Graph(n,adjacency_dict={v:[u for u in range(n) if A[v][u]] for v in range(n)}))
idx={cert(A):k for k,A in enumerate(G)}
par=list(range(len(G)))
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
nowe=0; dl=collections.Counter()
def add(k,edges,tag):
    global nowe
    A=[r[:] for r in G[k]]
    for e in edges:
        a,b=map(int,e.split('-')); A[a][b]=A[b][a]=1-A[a][b]
    c=cert(A)
    if c not in idx: nowe+=1; return
    t=idx[c]
    if f(t)!=f(k): dl[(tag,len(edges))]+=1
    par[f(k)]=f(t)
for line in open(sys.argv[1]):          # d<=6, numer = indeks globalny
    p=line.split(); add(int(p[0]),p[1:],'d<=6')
for fn in sys.argv[2:]:                 # pliki z PC: "indeks_globalny krawedzie..."
    for line in open(fn):
        p=line.split(); add(int(p[0]),p[1:],fn.split('/')[-1])
grp=collections.defaultdict(list)
for x in range(len(G)): grp[f(x)].append(x)
print("nowych grafow:",nowe)
print("polaczenia laczace wyspy (zrodlo, liczba ruchow):",dict(dl))
for r,m in sorted(grp.items(),key=lambda kv:-len(kv[1])):
    au=[round(autgrp(Graph(n,adjacency_dict={v:[u for u in range(n) if G[x][v][u]] for v in range(n)}))[1]) for x in m]
    print(f"  wyspa {len(m):4}: |Aut| {dict(sorted(collections.Counter(au).items()))}  {m if len(m)<10 else ''}")
