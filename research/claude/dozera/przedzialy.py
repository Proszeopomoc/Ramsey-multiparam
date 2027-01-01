#!/usr/bin/env python3
"""Claude, 1.01.2027 (spostrzezenie M. Machury: liczby sa podkrecone przez przedzialy). Ktory przedzial najbardziej zawyza granice?
Granica metoda GPT po zwezeniu przedzialow do wartosci z katalogu 656. To wyniki WARUNKOWE, nie twierdzenia."""
import io,contextlib
from math import comb
from functools import lru_cache
with contextlib.redirect_stdout(io.StringIO()): from granica_gpt import baza,r
L=[list(map(int,l.split())) for l in open('/tmp/k328.txt').read().split('\n')[1:] if l.strip()]; F=(1<<42)-1
st=set(); rr=set(); rb=set(); i33=set()
for a in L:
    b=[F&~x&~(1<<i) for i,x in enumerate(a)]
    for A,B in ((a,b),(b,a)):
        for v in range(42):
            st.add(bin(A[v]).count('1'))
            for w in range(42):
                if A[v]>>w&1: rr.add(bin(A[v]&A[w]).count('1')); rb.add(bin(A[v]&B[w]).count('1'))
                elif w!=v: rb.add(bin(A[v]&B[w]).count('1'))
print('w katalogu: stopien',min(st),'-',max(st),'(dowod: 17-24) | wspolni sasiedzi krawedzi w jej kolorze',min(rr),'-',max(rr),'(dowod: 0-13) | czerwoni do v i niebiescy do w',min(rb),'-',max(rb),'(dowod: 0-17)')
def granica(D,mm,m4,kmax):
    """D: stopnie w hoscie (5,5,42); mm: zakres wspolnych w kolorze; m4: zakres komorek (4,4); kmax: najwiekszy zbior bez czworki"""
    @lru_cache(None)
    def f(a,b,n,k):
        if a>b: a,b=b,a
        if k==0: return 1
        if k>n or k>=r(a,b) or a==1 or (a==4 and k>kmax): return 0
        if a==2: return baza[b,n,k]
        o=[comb(n,k)]+[f(a,b,n,j)*comb(n-j,k-j)//comb(k,j) for j in range(1,k)]
        if b==3:
            nj=n*((n-1)**2//4)//2
            if k==3:o.append(nj)
            if k==4:o.append(comb(n,4)-max(0,comb(n,3)-nj)*max(0,n-6))
            if k==5 and n>=5:q,z=divmod(n,5);o.append(q**(5-z)*(q+1)**z)
        R=range(max(0,n-r(a+1,b)),min(n-1,r(a,b+1)-1)+1)
        if a==4: R=[d for d in R if D[0]<=d<=D[1]]
        if (a,b)==(3,4): R=[d for d in R if mm[0]<=d<=mm[1] and m4[0]<=n-1-d<=m4[1]]
        if not len(R): return 0
        o.append(n*max(sum(f(a-1,b,d,j)*f(a,b-1,n-1-d,k-1-j) for j in range(k)) for d in R)//k); return min(o)
    return sum(f(4,4,42,k) for k in range(18))
S,M,Q=(min(st),max(st)),(min(rr),max(rr)),(min(rb),max(rb)); P=((17,24),(0,13),(0,17),17); b0=granica(*P)
print('udowodnione przedzialy: ',b0)
for n,x in (('zwezony stopien',(S,P[1],P[2],17)),('zwezeni wspolni w kolorze',(P[0],M,P[2],17)),('zwezone komorki (4,4)',(P[0],P[1],Q,17)),('wszystkie trzy',(S,M,Q,17)),('+ najwiekszy zbior bez czworki 16',(S,M,Q,16)),('+ 15',(S,M,Q,15)),('+ 14',(S,M,Q,14)),('+ 13',(S,M,Q,13)),('tylko najwiekszy zbior 14, reszta udowodniona',(P[0],P[1],P[2],14))):
    g=granica(*x); print(f'{n}: {g}  ({100*(1-g/b0):.1f}% mniej)')
