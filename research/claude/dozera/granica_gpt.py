#!/usr/bin/env python3
"""Claude, 1.01.2027: niezalezne przeliczenie granicy GPT: ile legalnych 43. wierzcholkow moze miec DOWOLNY dobry graf na 42 wierzcholkach."""
import io,contextlib,sys
from math import comb
from functools import lru_cache
with contextlib.redirect_stdout(io.StringIO()): from od_zera import rodz
R={(1,t):1 for t in range(1,7)}|{(2,t):t for t in range(2,7)}|{(3,3):6,(3,4):9,(3,5):14,(4,4):18,(4,5):25,(5,5):50}
r=lambda a,b:R[min(a,b),max(a,b)]
def niez(a,k):
    n=len(a)
    def go(m,k):
        if k==0: return 1
        s=0
        while m:
            v=m.bit_length()-1; m^=1<<v; s+=go(m&~a[v],k-1)
        return s
    return go((1<<n)-1,k)
baza={}
for b in (3,4):
    for n in range(0,r(3,b+1)):
        for k in range(0,b): baza[b,n,k]=max(niez(a,k) for a in rodz(b+1,n))
@lru_cache(None)
def f(a,b,n,k):
    if a>b: a,b=b,a
    if k==0: return 1
    if k>n or k>=r(a,b): return 0
    if a==1: return 0
    if a==2 and b in (3,4): return baza[b,n,k]
    if a==2: raise ValueError((a,b))
    o=[comb(n,k)]
    for j in range(1,k): o.append(f(a,b,n,j)*comb(n-j,k-j)//comb(k,j))
    if (a,b)==(3,3):
        nj=n*((n-1)**2//4)//2
        if k==3: o.append(nj)
        if k==4: o.append(comb(n,4)-max(0,comb(n,3)-nj)*max(0,n-6))
        if k==5 and n>=5: q,z=divmod(n,5); o.append(q**(5-z)*(q+1)**z)
    lo,hi=max(0,n-r(a+1,b)),min(n-1,r(a,b+1)-1)
    o.append(n*max(sum(f(a-1,b,d,j)*f(a,b-1,n-1-d,k-1-j) for j in range(k)) for d in range(lo,hi+1))//k)
    return min(o)
if __name__=='__main__':
    N=[f(4,4,42,k) for k in range(18)]; print(N); s=sum(N); print('suma',s,'| zgodna z GPT:',s==29856604192,'| odsetek wykluczonych',round(100*(1-s/2**42),4),'%')
    print('kontrola na mniejszych: granica dla (4,4) na 17 i (4,5) na 24 wierzcholkach:',sum(f(3,3,17,k) for k in range(6)),sum(f(3,4,24,k) for k in range(9)))
