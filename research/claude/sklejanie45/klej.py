#!/usr/bin/env python3
"""Claude, 1.01.2027: przyczyna sklejania w (4,5). Wierzcholek v; A = czerwone sasiedztwo, graf (3,5); B = niebieskie, graf (4,4).
Wiersz S_a = czerwoni sasiedzi a w B. Warunki miedzy A i B: W1 S_a bez czerwonego trojkata; W2 czerwona para a,a': S_a∩S_a' bez czerwonej krawedzi;
N2 niebieska para: poza S_a∪S_a' brak niebieskiego trojkata; N3 niebieska trojka: poza suma brak niebieskiej krawedzi; N4 niebieska czworka: suma pokrywa B."""
import sys,gzip,random,time
from itertools import combinations
from collections import Counter
from pysat.solvers import Solver
D='../../../data/mckay/'
def g6(l):
    l=l.strip(); n=ord(l[0])-63; bits=[(ord(c)-63)>>(5-i)&1 for c in l[1:] for i in range(6)]; a=[[0]*n for _ in range(n)]; k=0
    for j in range(1,n):
        for i in range(j): a[i][j]=a[j][i]=bits[k]; k+=1
    return n,a
def czyt(p): 
    import os; q=D+p; return [g6(l) for l in (open(q) if os.path.exists(q) else gzip.open(q+'.gz','rt')) if l.strip()]
def A35(d):
    o=[]
    for n,a in czyt(f'r35_{d}.g6'):
        if any(a[i][j] and a[i][k] and a[j][k] for i,j,k in combinations(range(n),3)): a=[[int(i!=j and not a[i][j]) for j in range(n)] for i in range(n)]
        o.append((n,a))
    return o
def kl(n,a,k,kol,W=None): W=range(n) if W is None else W; return [c for c in combinations(W,k) if all(a[i][j]==kol for i,j in combinations(c,2))]
def klauzule(A,B,wiersze=None,typy=('W1','W2','N2','N3','N4')):
    (d,a),(m,b)=A,B; W=list(range(d)) if wiersze is None else list(wiersze); x=lambda i,j:i*m+j+1; C=[]
    r3=kl(m,b,3,1); r2=kl(m,b,2,1); n3=kl(m,b,3,0); n2=kl(m,b,2,0)
    if 'W1' in typy: C+=[[-x(i,j) for j in t] for i in W for t in r3]
    if 'W2' in typy: C+=[[-x(i,j) for i in p for j in t] for p in kl(d,a,2,1,W) for t in r2]
    if 'N2' in typy: C+=[[x(i,j) for i in p for j in t] for p in kl(d,a,2,0,W) for t in n3]
    if 'N3' in typy: C+=[[x(i,j) for i in p for j in t] for p in kl(d,a,3,0,W) for t in n2]
    if 'N4' in typy: C+=[[x(i,j) for i in p] for p in kl(d,a,4,0,W) for j in range(m)]
    return C
def unsat(A,B,wiersze=None,typy=('W1','W2','N2','N3','N4'),lim=None):
    with Solver('cadical153' if lim is None else 'glucose4',bootstrap_with=klauzule(A,B,wiersze,typy)) as s:
        if lim is None: return not s.solve()
        s.conf_budget(lim); r=s.solve_limited(); return None if r is None else not r
def najmniej_wierszy(A,B,lim=20000):
    d=A[0]; W=list(range(d))
    if not unsat(A,B): return None
    best=None
    for pr in range(6):
        L=W[:]; random.shuffle(L); T=L[:]
        for w in L:
            U=[u for u in T if u!=w]
            if unsat(A,B,U): T=U
        if best is None or len(T)<len(best): best=sorted(T)
    return best
if __name__=='__main__':
    random.seed(1)
    for n,d in ((27,10),(27,9),(26,8),(26,9),(25,8),(25,7)):
        AA=A35(d); m=n-1-d; BB=czyt(f'r44_{m}.g6') if m<=17 else []
        if not BB: print(n,d,'brak B na',m); continue
        t=time.time(); P=[(i,j) for i in range(len(AA)) for j in range(len(BB))]; random.shuffle(P); il=zle=0; roz=Counter(); ty=Counter(); ks=Counter()
        for i,j in P:
            if time.time()-t>70: break
            u=unsat(AA[i],BB[j]); il+=1; zle+=u
            if u and il<=25:
                w=najmniej_wierszy(AA[i],BB[j]); roz[len(w)]+=1; a=AA[i][1]; ks[tuple(sorted(sum(a[p][q] for q in w) for p in w))]+=1
                for x in ('W1','W2','N2','N3','N4'): ty[x]+=not unsat(AA[i],BB[j],None,tuple(y for y in ('W1','W2','N2','N3','N4') if y!=x),30000)
        print(f'n={n} stopien {d} (A (3,5,{d}): {len(AA)}, B (4,4,{m}): {len(BB)}) sprawdzono {il} z {len(P)}; nie skleja sie {zle}; najmniej wierszy A: {dict(roz)}; niezbedne warunki (z 25): {dict(ty)}; stopnie w kawalku: {ks.most_common(3)}; {time.time()-t:.0f}s',flush=True)
