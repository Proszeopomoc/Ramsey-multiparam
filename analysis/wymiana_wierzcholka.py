# Ruch "wymien wierzcholek": z grafu G usun v, dobuduj nowy wierzcholek na wszystkie mozliwe sposoby (SAT, wszystkie rozwiazania).
# Laczymy wyspy: ruchy krawedziowe (plik z silnika) + ruchy wierzcholkowe. Dziala dla dowolnego (s,t).
import sys, collections, time
sys.path.insert(0,'analysis')
from pierwsze_grafy import g6
from pynauty import Graph, certificate
from dolozenie_wierzcholka import cliques
from pysat.solvers import Cadical153
f,s,t=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); edgefile=sys.argv[4] if len(sys.argv)>4 else None
L=[l.strip() for l in open(f) if l.strip()]
G=[g6(l) for l in L]; n=len(G[0])
def cert(A): m=len(A); return certificate(Graph(m,adjacency_dict={v:[u for u in range(m) if A[v][u]] for v in range(m)}))
def comp(A): m=len(A); return [[0 if i==j else 1-A[i][j] for j in range(m)] for i in range(m)]
idx={}
for k,A in enumerate(G):
    idx[cert(A)]=k
    if s==t: idx.setdefault(cert(comp(A)),k)
par=list(range(len(G)))
def fd(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
def comps(): return sorted(collections.Counter(fd(x) for x in range(len(G))).values(),reverse=True)
if edgefile:
    for line in open(edgefile):
        p=line.split(); k=int(p[0]); A=[r[:] for r in G[k]]
        for e in p[1:]:
            a,b=map(int,e.split('-')); A[a][b]=A[b][a]=1-A[a][b]
        c=cert(A)
        if c in idx: par[fd(k)]=fd(idx[c])
    print("tylko ruchy krawedziowe: wysp",len(comps()),comps()[:12],flush=True)
t0=time.time(); seen_cores=set(); new=set(); nsol=0
for k,A in enumerate(G):
    for v in range(n):
        keep=[u for u in range(n) if u!=v]; H=[[A[a][b] for b in keep] for a in keep]; m=n-1
        c=cert(H)
        if (c,k) in seen_cores: continue
        seen_cores.add((c,k))
        Rq=cliques(m,lambda i,j:H[i][j]==1,s-1); Bq=cliques(m,lambda i,j:i!=j and H[i][j]==0,t-1)
        sol=Cadical153()
        for q in Rq: sol.add_clause([-(x+1) for x in q])
        for q in Bq: sol.add_clause([(x+1) for x in q])
        while sol.solve():
            mdl=sol.get_model()[:m]; nsol+=1
            Nn=[1 if mdl[i]>0 else 0 for i in range(m)]
            A2=[H[i]+[Nn[i]] for i in range(m)]+[Nn+[0]]
            c2=cert(A2)
            if c2 in idx: par[fd(k)]=fd(idx[c2])
            else: new.add(c2)
            sol.add_clause([-(i+1) if mdl[i]>0 else (i+1) for i in range(m)])
print(f"z ruchem 'wymien wierzcholek': wysp {len(comps())} {comps()[:12]}  dobudowan {nsol}  NOWYCH grafow {len(new)}  [{time.time()-t0:.0f}s]",flush=True)
