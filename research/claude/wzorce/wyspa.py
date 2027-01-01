#!/usr/bin/env python3
"""Claude, 1.01.2027: jeden wzorzec dla calej wyspy 280 klas (rodziny 128,96,40,12,4), dopasowanie przez rodzine 40; potem wszystkie dobre uzupelnienia."""
import io,contextlib,random,json,time,os,threading
with contextlib.redirect_stdout(io.StringIO()): from laczenie import *
from pysat.solvers import Solver
def iso(x,y): # p: numery rodziny y -> numery rodziny x, zam
    (z1,m1,zn1,v),(z2,m2,zn2,w)=x,y; g=graf(z1,m1); h=graf(z2,m2); g1=dop(g) if zn1 else g; h1=dop(h) if zn2 else h
    i1,G=bezv(g1,v); i2,H=bezv(h1,w); p=[0]*N; p[w]=v
    for a,b in zip(pynauty.canon_label(G),pynauty.canon_label(H)): p[i2[b]]=i1[a]
    return p,zn1^zn2
B3=K[Z[3][0]]; opcje={}
for q in (0,1,4,5):
    L=pary[(min(q,3),max(q,3))]; o=[]
    for x,y in L:
        if q<3: x,y=y,x
        p,zam=iso(x,y); s=K[Z[q][0]]; s=perm(dop(s) if zam else s,p)
        w={tuple(sorted((p[a],p[b]))) for a,b in S[Z[q][0]]}
        roz={(i,j) for i,j in combinations(range(N),2) if (B3[i]^s[i])>>j&1}; o.append((roz|w,s,p,zam))
    o.sort(key=lambda t:len(t[0])); opcje[q]=o; print('rodzina',len(Z[q][1]),'-> 40: dopasowan',len(o),'wolnych krawedzi',[len(t[0]) for t in o])
best=None; from itertools import product
for t in product(*[opcje[q] for q in (0,1,4,5)]):
    fr=set(S[Z[3][0]]).union(*[u[0] for u in t])
    if best is None or len(fr)<len(best): best=fr; wyb=t
R,B=czworki(B3,best); u=unsat(R,B); print('cala wyspa 280: wolnych krawedzi',len(best),'czworek wspolnych',len(R),len(B),'JEDEN WZORZEC:','TAK' if u else 'NIE')
# kontrola: kazdy graf kazdej z 5 rodzin w tej numeracji zgadza sie poza wolnymi
ob=set()
for z,(s,p,zam) in {3:(B3,list(range(N)),0),**{q:(t[1],t[2],t[3]) for q,t in zip((0,1,4,5),wyb)}}.items():
    for m in Z[z][2]:
        g=graf(z,m); g=perm(dop(g) if zam else g,p); assert all((g[x]^B3[x])>>y&1==0 for x,y in combinations(range(N),2) if (x,y) not in best); ob.add(ind[kl2(g)])
print('klas zawierajacych wzorzec:',len(ob))
if u:
    rng=random.Random(2); naj=None
    for _ in range(12):
        r,b,E=zmniejsz(R,B,rng)
        if naj is None or len(E)<len(naj[2]): naj=(r,b,E)
    print('zmniejszony do',len(naj[2]),'krawedzi'); kol={e:B3[e[0]]>>e[1]&1 for e in naj[2]}
    json.dump(dict(czerwone=naj[0],niebieskie=naj[1]),open('wzorzec_wyspa280.json','w'))
    E=[e for e in combinations(range(N),2) if e not in kol]; var={e:k+1 for k,e in enumerate(E)}; s=Solver('cadical153')
    for c in combinations(range(N),5):
        Q=list(combinations(c,2)); g=[kol.get(e) for e in Q]
        if 0 not in g: s.add_clause([-var[e] for e in Q if e in var])
        if 1 not in g: s.add_clause([var[e] for e in Q if e in var])
    mod=0; kl=set(); nowe=0; T=time.time(); threading.Timer(300,lambda:(print('LIMIT modeli',mod,'klas',len(kl),'nowych',nowe,flush=True),os._exit(0))).start()
    while s.solve():
        m=set(x for x in s.get_model() if x>0); a=[0]*N; mod+=1
        for (x,y) in combinations(range(N),2):
            if kol.get((x,y),(var.get((x,y)) in m)): a[x]|=1<<y; a[y]|=1<<x
        k=ind.get(kl2(a)); nowe+=k is None; kl.add(k); s.add_clause([-v if v in m else v for v in var.values()])
    print('KONIEC: wszystkie dobre uzupelnienia:',mod,'klas',len(kl),'spoza katalogu',nowe,round(time.time()-T),'s',flush=True); os._exit(0)
