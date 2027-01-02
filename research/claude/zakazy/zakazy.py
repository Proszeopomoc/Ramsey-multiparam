"""Claude, 2.01.2027 (pomysl M. Machury: szukac ukladu 0/1, ktory NIE moze wystapic). Graf cykliczny na n wierzcholkach = ciag bitow x1..x_{n/2} (kolor odleglosci).
Kazda piatka {0,a,b,c,d} daje zakaz: bity na jej odleglosciach nie moga byc wszystkie rowne. Najmniejszy zestaw zakazow, ktory wyklucza wszystkie ciagi."""
import sys,random
from itertools import combinations as C
from collections import Counter
from pysat.solvers import Cadical153,Glucose4
def zak(n):
    dl=lambda i:min(i%n,-i%n); Z={}
    for q in C(range(1,n),4):
        K=(0,)+q; s=frozenset(dl(b-a) for a,b in C(K,2)); Z.setdefault(s,K)
    M=[]
    for s in sorted(Z,key=len):
        if not any(m<=s for m in M): M.append(s)
    return {m:Z[m] for m in M}
def unsat(S):
    with Cadical153() as s:
        for z in S: s.add_clause(list(z)); s.add_clause([-x for x in z])
        return not s.solve()
def rdzen(Z,prob,ziarno=0):
    rng=random.Random(ziarno);naj=None
    for _ in range(prob):
        L=list(Z); L.sort(key=lambda z:(len(z)+rng.random()*3))
        with Glucose4() as s: # pierwsze zgrubne ciecie przez zalozenia
            for i,z in enumerate(L): s.add_clause([-(1000+i)]+list(z)); s.add_clause([-(1000+i)]+[-x for x in z])
            if s.solve(assumptions=[1000+i for i in range(len(L))]): return None
            R=[L[v-1000] for v in s.get_core()]
        rng.shuffle(R); R.sort(key=lambda z:-len(z)); i=0
        while i<len(R):
            T=R[:i]+R[i+1:]
            if unsat(T): R=T
            else: i+=1
        if naj is None or len(R)<len(naj): naj=R
    return naj
if __name__=='__main__':
    for n in (41,42,43,44,45,46):
        Z=zak(n); k=rdzen(Z,40)
        print(f'n={n}: minimalnych zakazow {len(Z)}, wg dlugosci {sorted(Counter(map(len,Z)).items())}', 'istnieja dobre ciagi' if k is None else f'| wystarcza {len(k)} zakazow, dlugosci {sorted(Counter(map(len,k)).items())}',flush=True)
        if n==43:
            for z in sorted(k,key=lambda z:(len(z),sorted(z))): print('   bity',sorted(z),'piatka',Z[z])
