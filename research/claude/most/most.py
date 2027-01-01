#!/usr/bin/env python3
"""Claude, 1.01.2027: MOST małe -> duże liczby Ramseya samą arytmetyką (bez SAT, bez katalogów).

Dla (s,t,n) trzymamy przedział [e,E] możliwej liczby czerwonych krawędzi (None = brak dobrego kolorowania, czyli R(s,t) <= n).
Wierzchołek stopnia d: czerwone sąsiedztwo jest (s-1,t,d)-dobre, niebieskie (s,t-1,n-1-d)-dobre.
Warunki na liczby x_d wierzchołków stopnia d (całkowite):
  sum x_d = n,  sum d x_d = 2e  (parzystość),
  sum_v 2e(F-_v) = sum_v [d_v(n-2d_v) + 2e(F+_v)]   (tozsamosc2, Lean; McKay-Radziszowski 1997),
  usuwanie wierzchołka: (n-2) e(G) = sum_v e(G-v), e(G-v) w przedziale dla (s,t,n-1).
Przedziały są relaksacją: wynik to zawsze POPRAWNA górna granica R(s,t).
Tryb 'znane': w węzłach o znanej R(s,t) obcinamy tabelę do prawdziwej wartości (sprawdzamy jeden krok mostu).
"""
import sys
from functools import lru_cache
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
sys.setrecursionlimit(100000)
ZNANE = {(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25}
TRYB = 'czysty'; TOZ = True
def znana(s,t): return ZNANE.get((min(s,t),max(s,t)))

@lru_cache(None)
def prz(s,t,n,tryb,toz):
    if n == 0: return (0,0)
    if s == 1 or t == 1: return None
    if s == 2: return (0,0) if n < t else None
    if t == 2: return (n*(n-1)//2,)*2 if n < s else None
    if tryb == 'znane' and znana(s,t) and n >= znana(s,t): return None
    if s > t:
        r = prz(t,s,n,tryb,toz); N = n*(n-1)//2
        return None if r is None else (N-r[1], N-r[0])
    if n == 1: return (0,0)
    p = prz(s,t,n-1,tryb,toz)
    if p is None: return None
    D = []
    for d in range(n):
        a = prz(s-1,t,d,tryb,toz); b = prz(s,t-1,n-1-d,tryb,toz)
        if a and b:
            k = d*(n-2*d)
            D.append((d, 2*b[0]-k-2*a[1], 2*b[1]-k-2*a[0]))
    if not D: return None
    lo, hi = 0, n*(n-1)//2
    if n > 2:
        lo = -(-n*p[0]//(n-2)); hi = n*p[1]//(n-2)
    if lo > hi: return None
    m = len(D); d = [x[0] for x in D]
    A = [[1]*m+[0], d+[-2]]; L = [n,0]; U = [n,0]
    if toz:
        A += [[x[1] for x in D]+[0], [x[2] for x in D]+[0]]; L += [-np.inf,0]; U += [0,np.inf]
    c = np.zeros(m+1); w = []
    for z in (1,-1):
        c[-1] = z
        r = milp(c, constraints=LinearConstraint(np.array(A,float),L,U), integrality=np.ones(m+1),
                 bounds=Bounds([0]*m+[lo],[n]*m+[hi]))
        if r.status == 2: return None
        assert r.status == 0, (s,t,n,r.message)
        w.append(round(r.x[-1]))
    return tuple(w)

def gora(s,t,tryb,toz):
    n = 1
    while prz(s,t,n,tryb,toz) is not None: n += 1
    return n

if __name__ == '__main__':
    pary = [(3,3),(3,4),(3,5),(3,6),(3,7),(3,8),(3,9),(4,4),(4,5),(5,5)]
    print("(s,t)  prawda   ES+parz(czysto)  +tozsamosc(czysto)  ES+parz(znane mniejsze)  +tozsamosc(znane mniejsze)")
    for s,t in pary:
        out = []
        for tryb in ('czysty','znane'):
            for toz in (False,True):
                zap = ZNANE.pop((s,t),None); prz.cache_clear()
                out.append(gora(s,t,tryb,toz))
                if zap: ZNANE[(s,t)] = zap
        print((s,t), znana(s,t) or '43-46', *out, flush=True)
    prz.cache_clear()
    print("przedziały krawędzi (4,5,n) [znane mniejsze]:", {n: prz(4,5,n,'znane',True) for n in range(17,25)})
    print("przedziały krawędzi (4,4,n):", {n: prz(4,4,n,'znane',True) for n in range(13,18)}, " prawda: 15:[50,55] 16:[60,60] 17:[68,68]")
