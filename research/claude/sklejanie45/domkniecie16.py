#!/usr/bin/env python3
"""Claude, 1.01.2027: n=27, stopien 10: kazdy graf (3,5,10) wobec obu (4,4,16): blokujacy wzorzec k=5,6 albo najmniejszy wiekszy."""
import io,contextlib,time
with contextlib.redirect_stdout(io.StringIO()): from wzorce2 import *
BB=czyt('r44_16.g6'); wz={0:[[(1,5),(2,5),(3,4)],[(0,5),(1,5),(2,5),(3,4)],[(2,4),(3,5),(4,5)],[(2,3),(4,5)],[(0,1),(2,3),(4,5)]]}
bl={cert(6,[[int((min(i,j),max(i,j)) in E) for j in range(6)] for i in range(6)]) for E in wz[0]}
for d in (10,):
    for i,A in enumerate(A35(d)):
        if zawiera(A,bl,6): continue
        t=time.time(); print('bez wzorca: graf',i,'krawedzi',sum(map(sum,A[1]))//2,'skleja sie?',not unsat(A,BB[0]),round(time.time()-t),'s',flush=True)
        for k in (7,8):
            ok=None
            for w in combinations(range(d),k):
                u=unsat(A,BB[0],w,('W1','W2','N2','N3','N4'),300000)
                if u: ok=w; break
            print('  najmniejszy blokujacy kawalek k=',k,ok,round(time.time()-t),'s',flush=True)
            if ok: break
