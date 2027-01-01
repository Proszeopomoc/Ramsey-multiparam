#!/usr/bin/env python3
"""Claude, 1.01.2027: czy wzorzec rodziny zawiera sie w dobrym grafie SPOZA katalogu 656? Ustalone krawedzie wzorca, reszta wolna, SAT, wypisywanie modeli."""
import json,sys,time,threading
from itertools import combinations
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from wspolne import *
from pysat.solvers import Solver
nrw=int(sys.argv[1]); limit=float(sys.argv[2]); W=json.load(open('wzorce_rodzin.json'))[nrw]
kol={}
for c in W['czerwone']:
    for e in kr(c): kol[e]=1
for c in W['niebieskie']:
    for e in kr(c): kol[e]=0
wol=[e for e in combinations(range(N),2) if e not in kol]; var={e:k+1 for k,e in enumerate(wol)}
s=Solver('cadical153'); ile=0
for c in combinations(range(N),5):
    E=list(combinations(c,2)); f=[kol.get(e) for e in E]
    if 0 not in f: s.add_clause([-var[e] for e in E if e in var]); ile+=1
    if 1 not in f: s.add_clause([var[e] for e in E if e in var]); ile+=1
print('wzorzec',nrw,'rodzina',len(W['klasy']),'ustalonych',len(kol),'wolnych',len(wol),'klauzul',ile,flush=True)
T=time.time(); klasy=set(); nowe=0; mod=0
import os
threading.Timer(limit,lambda:(print('LIMIT: modeli',mod,'klas',len(klasy),'nowych',nowe,flush=True),os._exit(0))).start()
while s.solve():
    m=set(x for x in s.get_model() if x>0); a=[0]*N; mod+=1
    for (x,y) in combinations(range(N),2):
        if kol.get((x,y),(var.get((x,y)) in m)): a[x]|=1<<y; a[y]|=1<<x
    assert dobry(a); k=ind.get(kl2(a))
    if k is None:
        nowe+=1; print('NOWY GRAF',[hex(v) for v in a],flush=True)
    klasy.add(k); s.add_clause([-v if v in m else v for v in var.values()])
print('KONIEC (wyczerpane): modeli',mod,'klas',len(klasy),'nowych',nowe,'czas',round(time.time()-T)); os._exit(0)
