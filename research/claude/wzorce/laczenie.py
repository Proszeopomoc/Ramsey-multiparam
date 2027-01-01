#!/usr/bin/env python3
"""Claude, 1.01.2027: laczenie rodzin - jeden wzorzec dla kilku zarodkow, numeracje dopasowane przez wspolne K41."""
import time,random,sys
from itertools import combinations
import pynauty
from wspolne import *
def bezv(a,v):
    idx=[i for i in range(N) if i!=v]; pos={x:k for k,x in enumerate(idx)}
    return idx,pynauty.Graph(41,adjacency_dict={pos[i]:[pos[j] for j in idx if a[i]>>j&1] for i in idx})
def perm(a,p): # wierzcholek i -> p[i]
    b=[0]*N
    for i in range(N):
        for j in range(N):
            if a[i]>>j&1: b[p[i]]|=1<<p[j]
    return b
nr={}; repr_={}
for z,(i,c,o) in enumerate(Z):
    for m,k in o.items(): nr[k]=z; repr_.setdefault(k,(z,m))
T=time.time(); tab={}
for k,(z,m) in repr_.items():
    g=flip(K[Z[z][0]],[e for q,e in enumerate(S[Z[z][0]]) if m>>q&1])
    for zn,h in ((0,g),(1,dop(g))):
        for v in range(N):
            idx,G=bezv(h,v); tab.setdefault(pynauty.certificate(G),[]).append((z,m,zn,v))
print('wspolne K41: wpisow',sum(map(len,tab.values())),'klas',len(tab),round(time.time()-T),'s',flush=True)
def graf(z,m): return flip(K[Z[z][0]],[e for q,e in enumerate(S[Z[z][0]]) if m>>q&1])
pary={}
for L in tab.values():
    for x,y in combinations(L,2):
        if x[0]!=y[0] and x[2]==0: pary.setdefault((min(x[0],y[0]),max(x[0],y[0])),[]).append((x,y) if x[0]<y[0] else (y,x))
print('powiazania rodzin (numer zarodka w kolejnosci 128,96,48,40,12,4):',{k:len(v) for k,v in sorted(pary.items())})
def dopasuj(x,y): # zwraca zarodek z rodziny y w numeracji rodziny x i jego wolne krawedzie
    (z1,m1,zn1,v),(z2,m2,zn2,w)=x,y; g=graf(z1,m1); h=graf(z2,m2); g1=dop(g) if zn1 else g; h1=dop(h) if zn2 else h
    i1,G=bezv(g1,v); i2,H=bezv(h1,w); l1=pynauty.canon_label(G); l2=pynauty.canon_label(H); p=[0]*N; p[w]=v
    for a,b in zip(l1,l2): p[i2[b]]=i1[a]
    zam=zn1^zn2; s=K[Z[z2][0]]; s=perm(dop(s) if zam else s,p); wol={tuple(sorted((p[a],p[b]))) for a,b in S[Z[z2][0]]}
    return s,wol
wynik={}
for (a,b),L in sorted(pary.items()):
    random.Random(1).shuffle(L); A=K[Z[a][0]]; WA=set(S[Z[a][0]]); best=None
    for x,y in L[:400]:
        s,w=dopasuj(x,y); roz={(i,j) for i,j in combinations(range(N),2) if (A[i]^s[i])>>j&1}; fr=roz|WA|w
        if best is None or len(fr)<best[0]: best=(len(fr),fr,s,w)
    R,B=czworki(A,best[1]); u=unsat(R,B); print(f'rodziny {len(Z[a][1])}+{len(Z[b][1])}: najlepsze dopasowanie {len(best[1])} krawedzi wolnych, wspolny wzorzec:','TAK' if u else 'NIE',flush=True)
    wynik[a,b]=(u,best)
# proba: cala wyspa 280 i zachlannie od kazdego zarodka
for st in range(len(Z)):
    A=K[Z[st][0]]; fr=set(S[Z[st][0]]); ob={st}
    for (a,b),(u,be) in sorted(wynik.items(),key=lambda t:t[1][1][0]):
        if a!=st: continue
        f2=fr|be[1]
        if unsat(*czworki(A,f2)): fr=f2; ob.add(b)
    print('od rodziny',len(Z[st][1]),'jeden wzorzec obejmuje rodziny',[len(Z[q][1]) for q in sorted(ob)],'razem klas',sum(len(Z[q][1]) for q in ob),'wolnych krawedzi',len(fr))
