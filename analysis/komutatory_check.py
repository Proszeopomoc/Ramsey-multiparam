# Sprawdza, czy grafy koncowe z komutatory.c sa nowe (spoza katalogu 656) i niezaleznie czy sa (5,5).
import sys, collections
sys.path.insert(0,'analysis')
from pierwsze_grafy import g6
from pynauty import Graph, certificate
from dolozenie_wierzcholka import cliques
L=[l.strip() for l in open('data/r55_42some.g6') if l.strip()]
n=42
def cert(A): return certificate(Graph(n,adjacency_dict={v:[u for u in range(n) if A[v][u]] for v in range(n)}))
def comp(A): return [[0 if i==j else 1-A[i][j] for j in range(n)] for i in range(n)]
known=set()
G=[g6(l) for l in L]
for A in G: known.add(cert(A)); known.add(cert(comp(A)))
stat=collections.Counter(); new=[]
seen=set()
for line in open(sys.argv[1]):
    p=line.split(); k=int(p[0]); A=[r[:] for r in G[k]]
    for e in p[1:]:
        a,b=map(int,e.split('-')); A[a][b]=A[b][a]=1-A[a][b]
    c=cert(A)
    if c in seen: continue
    seen.add(c)
    if c in known: stat[(len(p)-1,'katalog')]+=1
    else:
        ok = not cliques(n,lambda i,j:A[i][j]==1,5) and not cliques(n,lambda i,j:i!=j and A[i][j]==0,5)
        stat[(len(p)-1,'NOWY' if ok else 'BLAD')]+=1
        if ok: new.append(line)
print("roznych grafow koncowych wg (liczba ruchow, wynik):",dict(sorted(stat.items())))
print("NOWYCH grafow (5,5) na 42:",len(new))
for l in new[:5]: print("  ",l.strip())
