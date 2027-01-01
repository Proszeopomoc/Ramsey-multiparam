#!/usr/bin/env python3
"""Claude, 1.01.2027: ktore pole tabeli (zamkniete komorki, luz 0) blokuje nowy wierzcholek. Komorka (X,Y) z luzem 0: nowy nie moze byc czerwony do calego X i niebieski do calego Y."""
import time
from collections import Counter
from pysat.solvers import Solver
Z={'(3,5)+(5,3) krawedzie':{(2,0),(0,2)},'(3,4)+(4,3)':{(2,1),(1,2)},'(2,5)+(5,2) trojkaty':{(3,0),(0,3)},'(3,3)':{(2,2)},'(2,4)+(4,2)':{(3,1),(1,3)},'(2,3)+(3,2)':{(3,2),(2,3)}}
Z['krawedzie+(3,4)']=Z['(3,5)+(5,3) krawedzie']|Z['(3,4)+(4,3)']; Z['krawedzie+(3,4)+(3,3)']=Z['krawedzie+(3,4)']|{(2,2)}
Z['trojkaty+(3,4)']=Z['(2,5)+(5,2) trojkaty']|Z['(3,4)+(4,3)']; Z['trojkaty+krawedzie']=Z['(2,5)+(5,2) trojkaty']|Z['(3,5)+(5,3) krawedzie']
Z['tylko (2,5)']={(3,0)}; Z['tylko (5,2)']={(0,3)}
wyn=Counter(); ile=0; T=time.time(); przyk={}
def grafy():
    kl=None
    for l in open('/tmp/zamki.txt'):
        if l[0]=='G':
            if kl is not None: yield kl
            kl={}; continue
        q=list(map(int,l.split())); a=q[0]; kl.setdefault((a,q[1]),[]).append([-(v+1) for v in q[2:2+a]]+[v+1 for v in q[2+a:]])
    yield kl
for g in grafy():
    ile+=1
    for naz,t in Z.items():
        with Solver('cadical153') as s:
            for k in t:
                for c in g.get(k,[]): s.add_clause(c)
            u=not s.solve()
        wyn[naz]+=u
    if ile%80==0 or ile==328: print(ile,round(time.time()-T),'s',dict(wyn),flush=True)
    if time.time()-T>480: break
print('grafow',ile); [print(f'  {n}: blokuje w {wyn[n]} z {ile}') for n in Z]
