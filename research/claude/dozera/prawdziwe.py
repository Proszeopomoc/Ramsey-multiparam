#!/usr/bin/env python3
"""Claude, 1.01.2027 (spostrzezenie M. Machury): prawdziwe, pelne listy grafow (4,4,n) zamiast szacunkow w granicy GPT. Zalezy od pelnosci list McKaya (4,4,n)."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import granica_gpt as G
f0=G.f; old=sum(f0(4,4,42,k) for k in range(18))
T={}
for l in open('r44max.txt'): n,c,a,b,e,s=map(int,l.split()); T[n]=(a,b,e)
print('n: szacunek (k=3,4,5) -> prawda'); [print(' ',n,[f0(3,3,n,k) for k in (3,4,5)],'->',T[n]) for n in sorted(T)]
from functools import lru_cache
@lru_cache(None)
def f(a,b,n,k):
    if a>b: a,b=b,a
    if (a,b)==(3,3) and k in (3,4,5) and n in T: return T[n][k-3]
    return f0.__wrapped__(a,b,n,k)
G.f=f
N=[f(4,4,42,k) for k in range(18)]; print('SUMA: szacunki',old,'-> prawdziwe listy (4,4)',sum(N),f'({100*(1-sum(N)/old):.1f}% mniej)')
