#!/usr/bin/env python3
"""Claude, 1.01.2027: czy R(3,7)=23 jest dobrze policzone? Wlasne sprawdzenie (pytanie M. Machury).
Dolna: 191 grafow na 22 wierzch. bez K3 i bez 7 niezaleznych. Gorna: w grafie (3,7) na 23 wierzch. kazdy v ma stopien 5 lub 6
(stopien <=6, bo sasiedzi niezalezni; niesasiedzi 22-d <= R(3,6)-1 = 17), a niesasiedzi tworza graf (3,6) na 17 lub 16 wierzch. Sklejamy z kazdym takim grafem (SAT)."""
import gzip,time
from itertools import combinations
from pysat.solvers import Solver
from male import g6,kliki
D='../../../data/'
def czyt(p): return [g6(l) for l in (gzip.open(p,'rt') if p.endswith('.gz') else open(p)) if l.strip()]
def dop(a,n): return [((1<<n)-1)&~a[i]&~(1<<i) for i in range(n)]
def norm(L,s,t):
    o=[]
    for a,n in L:
        d=dop(a,n)
        if kliki(a,n,s): a,d=d,a
        assert not kliki(a,n,s) and not kliki(d,n,t); o.append((a,n))
    return o
L=norm(czyt(D+'r37_22.g6'),3,7); print('dolna granica: grafow na 22 wierzcholkach sprawdzonych',len(L))
wyj=[]
for q,(a,n) in enumerate(L):
    d=dop(a,n); e=[c for c,_ in kliki(a,n,2)]; i6=[c for c,_ in kliki(d,n,6)]
    with Solver('cadical153',bootstrap_with=[[-(v+1) for v in c] for c in e]+[[v+1 for v in c] for c in i6]) as s: assert not s.solve()
    pr=[c for c,W in kliki(a,n,1) if bin(W).count('1')==6]; pb=[c for c,W in kliki(d,n,5) if bin(W).count('1')==2]
    with Solver('cadical153',bootstrap_with=[[-(v+1) for v in c] for c in pr]+[[v+1 for v in c] for c in pb]) as s:
        if s.solve(): wyj.append((q,sum(bin(x).count('1') for x in a)//2,sorted(bin(x).count('1') for x in a),len(pr),len(pb)))
print('wszystkie nierozszerzalne (dokladnie, SAT); wyjatek od reguly pelnych komorek:',wyj)
def klej(H,n,k): # v ma k sasiadow w_1..w_k (niezaleznych), kazdy laczy sie z podzbiorem H
    d=dop(H,n); x=lambda i,h:i*n+h+1; s=Solver('cadical153')
    for c,_ in kliki(H,n,2):
        for i in range(k): s.add_clause([-x(i,c[0]),-x(i,c[1])])
    # brak 7 niezaleznych: j sasiadow + (7-j) z H (v niepotrzebne: v + 6 z H wykluczone, bo H jest (3,6))
    for j in range(1,min(k,7)+1):
        T=[c for c,_ in kliki(d,n,7-j)] if j<7 else [()]
        for I in combinations(range(k),j):
            for c in T: s.add_clause([x(i,h) for i in I for h in c])
    # lamanie symetrii nie jest potrzebne
    r=s.solve(); s.delete(); return r
for n,k,p in ((17,5,'r36_17.g6'),(16,6,'r36_16.g6.gz')):
    L=norm(czyt(D+p),3,6); t=time.time(); ile=0
    for a,_ in L: ile+=klej(a,n,k)
    print(f'gorna granica: stopien {k}, niesasiedzi = graf (3,6) na {n}: grafow {len(L)}, daje sie skleic {ile}, {time.time()-t:.0f} s',flush=True)
