#!/usr/bin/env python3
"""Claude, 1.01.2027: (5,5): pelna strona A = graf (4,5) na 24 wierzcholkach (czerwone sasiedztwo v). Kawalek T drugiej strony C (niebieskie sasiedztwo, typ (5,4)).
Zmienna x(c,a) = czerwona. Warunki: brak czerwonej i niebieskiej K5 zlozonej z i wierzcholkow T i 5-i wierzcholkow A. Od jakiego rozmiaru T sklejenie jest niemozliwe?"""
import sys,gzip,random,time
from itertools import combinations
from pysat.solvers import Solver
D='../../../data/'
def g6(l):
    l=l.strip(); n=ord(l[0])-63; b=[(ord(c)-63)>>(5-i)&1 for c in l[1:] for i in range(6)]; a=[0]*n; k=0
    for j in range(1,n):
        for i in range(j):
            if b[k]: a[i]|=1<<j; a[j]|=1<<i
            k+=1
    return n,a
def dop(n,a): return [((1<<n)-1)&~x&~(1<<i) for i,x in enumerate(a)]
def kl(n,a,k):
    o=[]
    def go(c,cand):
        if len(c)==k: o.append(tuple(c)); return
        while cand:
            v=cand.bit_length()-1; cand^=1<<v; go(c+[v],cand&a[v])
    go([],(1<<n)-1); return o
def probka(ile,rng):
    L=[l for l in gzip.open(D+'r45_24.g6.gz','rt') if l.strip()]; o=[]
    for l in rng.sample(L,ile):
        n,a=g6(l); a=dop(n,a) if kl(n,a,4) else a; assert not kl(n,a,4) and not kl(n,dop(n,a),5); o.append((n,a))
    return o
K=[g6(l) for l in open(D+'r55_42some.g6') if l.strip()]
def strona(rng): # prawdziwa strona niebieska typu (5,4) z katalogu (20-22 wierzcholki)
    while True:
        n,a=rng.choice(K); a=dop(n,a) if rng.random()<.5 else a; v=rng.randrange(n); W=[i for i in range(n) if i!=v and not a[v]>>i&1]
        if len(W)>=20: return a,W
def pod(a,W): return len(W),[sum(1<<j for j,y in enumerate(W) if a[x]>>y&1) for x in W]
def solver(T,A,typ='cadical153'):
    (k,t),(n,a)=T,A; x=lambda c,v:c*n+v+1; s=Solver(typ); na,nt=dop(n,a),dop(k,t)
    for i in range(1,5):
        for c in kl(k,t,i):
            for q in kl(n,a,5-i): s.add_clause([-x(u,v) for u in c for v in q])
        for c in kl(k,nt,i):
            for q in kl(n,na,5-i): s.add_clause([x(u,v) for u in c for v in q])
    return s
def stan(T,A,lim):
    s=solver(T,A,'glucose4')
    import threading
    z=threading.Timer(lim,s.interrupt); z.start(); r=s.solve_limited(expect_interrupt=True); z.cancel(); s.delete()
    return r
if __name__=='__main__':
    rng=random.Random(int(sys.argv[1])); lim=float(sys.argv[2]); ks=[int(k) for k in sys.argv[3].split(',')]; il=int(sys.argv[4])
    AA=probka(il,rng)
    for q,A in enumerate(AA):
        a,W=strona(rng); rng.shuffle(W)
        for k in ks:
            t=time.time(); r=stan(pod(a,W[:k]),A,lim); print(f'A nr {q} (krawedzi {sum(bin(x).count("1") for x in A[1])//2}), kawalek {k}: {"skleja sie" if r else "NIE SKLEJA SIE" if r is False else "limit"} {time.time()-t:.1f}s',flush=True)
            if r is None: break
