#!/usr/bin/env python3
"""Claude, 1.01.2027: wzorce T na k=5,6 wierzcholkach wobec B (4,4,m), i czy sa nieuniknione w grafach (3,5,d)."""
import sys,time,random
from klej import *
import pynauty
def cert(n,a): return pynauty.certificate(pynauty.Graph(n,adjacency_dict={i:[j for j in range(n) if a[i][j]] for i in range(n)}))
def zawiera(A,bl,k): # czy A zawiera jako indukowany podgraf ktorys z blokujacych (certyfikaty)
    n,a=A
    return any(cert(k,[[a[p][q] for q in w] for p in w]) in bl for w in combinations(range(n),k))
if __name__=='__main__':
    random.seed(3); t0=time.time()
    for m,ile in ((16,2),(15,6),(14,4)):
        BB=czyt(f'r44_{m}.g6'); random.shuffle(BB)
        for bi,B in enumerate(BB[:ile]):
            blok={}
            for k in (5,6):
                TT=A35(k); b=set(); lim=0
                for T in TT:
                    u=unsat(T,B,None,('W1','W2','N2','N3','N4'),60000)
                    if u: b.add(cert(*T))
                    lim+=u is None
                blok[k]=b; op=[f'{sum(T[1][i][j] for i,j in combinations(range(k),2))}kr' for T in TT if cert(*T) in b]
                wyn={}
                for d in (8,9,10,11,12):
                    if m+d+1>=24: AA=A35(d); wyn[d]=f'{sum(zawiera(A,b,k) for A in AA)}/{len(AA)}'
                print(f'B (4,4,{m}) nr {bi}: wzorcow k={k}: {len(TT)}, blokuje {len(b)} {op[:8]}, limit {lim}; grafy (3,5,d) zawierajace blokujacy: {wyn}; {time.time()-t0:.0f}s',flush=True)
                if time.time()-t0>520: sys.exit()
