# Dwa grafy K42 z Delta=2 (linie 42 i 256 r55_42some.g6) maja wspolne rdzenie H na 41 wierzch.
# Sklejamy H + v (z grafu 42) + v' (z grafu 256) = 43 wierzcholki; krawedz v-v' na 2 sposoby. Liczymy K5.
import sys, itertools
sys.path.insert(0,'analysis')
from pierwsze_grafy import g6
from pynauty import Graph, certificate, canon_label
from dolozenie_wierzcholka import cliques
L=[l.strip() for l in open('data/r55_42some.g6') if l.strip()]
A=g6(L[41]); B=g6(L[255])
def sub(X,keep): return [[X[a][b] for b in keep] for a in keep]
def canon(X):
    n=len(X); lab=canon_label(Graph(n,adjacency_dict={v:[u for u in range(n) if X[v][u]] for v in range(n)}))
    return lab  # lab[i] = wierzcholek oryginalny na pozycji kanonicznej i
best=None
for va in range(42):
    ka=[u for u in range(42) if u!=va]; Ha=sub(A,ka)
    ca=certificate(Graph(41,adjacency_dict={v:[u for u in range(41) if Ha[v][u]] for v in range(41)}))
    for vb in range(42):
        kb=[u for u in range(42) if u!=vb]; Hb=sub(B,kb)
        cb=certificate(Graph(41,adjacency_dict={v:[u for u in range(41) if Hb[v][u]] for v in range(41)}))
        if ca!=cb: continue
        la=canon(Ha); lb=canon(Hb)   # pozycja kanoniczna -> indeks w Ha / Hb
        # izomorfizm Hb -> Ha: wierzcholek lb[i] w Hb odpowiada la[i] w Ha
        mapb={lb[i]:la[i] for i in range(41)}
        # sasiedztwo v' (z B) przeniesione na indeksy Ha
        Nb=[0]*41
        for j in range(41): Nb[mapb[j]]=B[vb][kb[j]]
        Na=[A[va][ka[j]] for j in range(41)]
        for e in (0,1):
            M=[[0]*43 for _ in range(43)]
            for i in range(41):
                for j in range(41): M[i][j]=Ha[i][j]
                M[i][41]=M[41][i]=Na[i]; M[i][42]=M[42][i]=Nb[i]
            M[41][42]=M[42][41]=e
            r=len(cliques(43,lambda i,j:M[i][j]==1,5)); b=len(cliques(43,lambda i,j:i!=j and M[i][j]==0,5))
            diff=sum(Na[i]!=Nb[i] for i in range(41))
            print(f"rdzen: usun {va} z G42, {vb} z G256 | v i v' roznia sie na {diff} z 41 | krawedz v-v' {'czerw' if e else 'nieb'}: czerwonych K5 {r}, niebieskich K5 {b}",flush=True)
