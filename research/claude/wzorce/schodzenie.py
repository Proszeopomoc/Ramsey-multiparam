#!/usr/bin/env python3
"""Claude, 1.01.2027: ile krawedzi zarodka trzeba ustalic, zeby jedynymi dobrymi uzupelnieniami byly grafy z katalogu? Losowy podzbior f krawedzi ustalony, reszta wolna."""
import sys,time,random,os,threading,json
from itertools import combinations
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from wspolne import *
from pysat.solvers import Solver
z,f,ziarno,limit=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
A=K[Z[z][0]]; E=list(combinations(range(N),2)); random.Random(ziarno).shuffle(E)
kol={e:A[e[0]]>>e[1]&1 for e in E[:f]}; var={e:k+1 for k,e in enumerate(E[f:])}
s=Solver('cadical153'); ile=0
for c in combinations(range(N),5):
    Q=list(combinations(c,2)); g=[kol.get(e) for e in Q]
    if 0 not in g: s.add_clause([-var[e] for e in Q if e in var]); ile+=1
    if 1 not in g: s.add_clause([var[e] for e in Q if e in var]); ile+=1
T=time.time(); mod=0; kl=set(); nowe=0; opis=f'zarodek {len(Z[z][1])} ustalone {f} wolne {861-f} ziarno {ziarno} klauzul {ile}'
threading.Timer(limit,lambda:(print(opis,'LIMIT',int(limit),'s: modeli',mod,'klas',len(kl),'nowych',nowe,flush=True),os._exit(0))).start()
while s.solve():
    m=set(x for x in s.get_model() if x>0); a=[0]*N; mod+=1
    for (x,y) in combinations(range(N),2):
        if kol.get((x,y),(var.get((x,y)) in m)): a[x]|=1<<y; a[y]|=1<<x
    assert dobry(a); k=ind.get(kl2(a))
    if k is None: nowe+=1; print('NOWY GRAF',[hex(v) for v in a],flush=True)
    kl.add(k); s.add_clause([-v if v in m else v for v in var.values()])
print(opis,'KONIEC: modeli',mod,'klas',len(kl),'nowych',nowe,'czas',round(time.time()-T,1),flush=True); os._exit(0)
