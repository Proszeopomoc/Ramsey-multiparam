#!/usr/bin/env python3
"""Claude, 1.01.2027 (pytanie M. Machury: kiedy kara 1 zmienia sie na 7?). Kara c = c kolejnych rozmiarow n = p+q-1, p+q-2, ..., R, ktore trzeba wykluczyc.
Dla kazdego n: (P) parzystosc: jedyny mozliwy stopien i n*d nieparzyste; (L) liczenie trojkatow (Goodman): suma po v krawedzi czerwonych w N_r i niebieskich w N_b
musi byc rowna 3C(n,3)-1,5*suma d_r d_b, a zakresy krawedzi biora sie z prawdziwych grafow mniejszych pol; (G) zostaje sklejanie grafow / komputer."""
import io,contextlib,gzip,glob,re
with contextlib.redirect_stdout(io.StringIO()): from od_zera import rodz
from math import comb
E={} # (s,t,n) -> (min,max) czerwonych krawedzi, s<=t
def dod(s,t,n,e):
    a=E.get((s,t,n),(10**9,-1)); E[s,t,n]=(min(a[0],e),max(a[1],e))
for t in range(2,10):
    for n in range(0,t): dod(2,t,n,0)
for k in (3,4,5):
    for n in range(0,14):
        for a in rodz(k,n): dod(3,k,n,sum(bin(x).count('1') for x in a)//2)
def plik(s,t,p):
    for l in (gzip.open(p,'rt') if p.endswith('gz') else open(p)):
        if not l.strip(): continue
        n=ord(l[0])-63; e=sum(bin(ord(c)-63).count('1') for c in l.strip()[1:]); m=comb(n,2)
        if s==3: e=min(e,m-e) if n>6 else e
        dod(s,t,n,e)
        if s==t: dod(s,t,n,m-e)
D='../../../data/'
for p in glob.glob(D+'mckay/r36_1[4-7].g6*'): plik(3,6,p)
for p in glob.glob(D+'mckay/r44_*.g6*'): plik(4,4,p)
plik(3,7,D+'r37_22.g6'); E[3,7,21]=(51,63); E[3,7,20]=(44,60); E[3,8,27]=(85,94); E[4,5,24]=(116,132) # (3,7,20),(3,7,21),(3,8,27): minimum z literatury
R={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25}
r=lambda a,b:(max(a,b) if min(a,b)==2 else R[min(a,b),max(a,b)])
def zak(s,t,n): # zakres krawedzi koloru "s" w grafie (s,t) na n
    if s<=t: return E.get((s,t,n))
    x=E.get((t,s,n)); return x and (comb(n,2)-x[1],comb(n,2)-x[0])
def powod(s,t,n,p,q):
    st=[d for d in range(max(0,n-q),min(n-1,p-1)+1)]
    if not st: return 'brak stopni',st
    lo,hi=[],[]
    for d in st:
        a=zak(s-1,t,d); b=zak(t-1,s,n-1-d) # niebieskie krawedzie w N_b: kolor bez K_{t-1}
        if a is None or b is None: return '? brak danych',st
        g=(n-1)*(n-2)/2-1.5*d*(n-1-d); lo.append(a[0]+b[0]-g); hi.append(a[1]+b[1]-g)
    if n%2 and all(d%2 for d in st): return 'PARZYSTOSC',st
    if max(hi)<0 or min(lo)>0: return f'LICZENIE (brakuje {-max(hi):g})' if max(hi)<0 else 'LICZENIE',st
    zost=[d for d,h in zip(st,hi) if h>=0]
    if n%2:
        # wszystkie stopnie z h>=0 nieparzyste i pozostale ujemne: sprawdz czy mieszanka mozliwa z choc jednym parzystym
        par=[h for d,h in zip(st,hi) if d%2==0]
        if par and max(par)+(n-1)*max(hi)<0: return 'LICZENIE + PARZYSTOSC',st
    return f'SKLEJANIE (zapas {max(hi):g} na wierzcholek)',st
if __name__=='__main__':
    for (s,t),x in list(R.items())+[((5,5),43)]:
        p,q=(r(s-1,t),r(s,t-1)) if (s,t)!=(5,5) else (25,25); print(f'\n({s},{t}) = {p}+{q}-{p+q-x}'+(' (43 zalozone)' if s==5 else ''))
        for n in range(p+q-1,x-1,-1): w,st=powod(s,t,n,p,q); print(f'   szczebel {p+q-n}: n={n}, luz {p+q-1-n}, stopnie {st[0]}-{st[-1]}: {w}')
