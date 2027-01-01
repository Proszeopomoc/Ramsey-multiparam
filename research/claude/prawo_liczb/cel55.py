#!/usr/bin/env python3
"""Claude, 1.01.2027: prawo_tabel dla (5,5). Niech E(d) = najwiecej czerwonych krawedzi w grafie (4,5) na d wierzcholkach. n jest wykluczone samymi liczbami, gdy
dla kazdego d+m=n-1, d,m<=24:  E(d)+E(m) < C(m,2) + d^2 - n d/2. Porownanie z tym, co juz osiagaja prawdziwe grafy (dolne oszacowanie E: podgrafy grafow (4,5,24) i strony grafow (5,5,42))."""
import gzip
from math import comb
D='../../../data/'
def g6(l):
    l=l.strip(); n=ord(l[0])-63; b=[(ord(c)-63)>>(5-i)&1 for c in l[1:] for i in range(6)]; a=[0]*n; k=0
    for j in range(1,n):
        for i in range(j):
            if b[k]: a[i]|=1<<j; a[j]|=1<<i
            k+=1
    return n,a
E={}
def dod(d,e): E[d]=max(E.get(d,0),e)
for l in gzip.open(D+'r45_24.g6.gz','rt'):
    if not l.strip(): continue
    e=sum(bin(ord(c)-63).count('1') for c in l.strip()[1:]); e2=min(e,276-e)
    if e2<126: continue
    n,a=g6(l); a=[((1<<n)-1)&~x&~(1<<i) for i,x in enumerate(a)] if e!=e2 else a; W=(1<<n)-1; dod(24,e2)
    for st in range(6):
        v=min((i for i in range(n) if W>>i&1),key=lambda i:bin(a[i]&W).count('1')); W&=~(1<<v); dod(bin(W).count('1'),sum(bin(a[i]&W).count('1') for i in range(n) if W>>i&1)//2)
for l in open(D+'r55_42some.g6'):
    if not l.strip(): continue
    n,a=g6(l); c=[((1<<n)-1)&~x&~(1<<i) for i,x in enumerate(a)]
    for A in (a,c):
        for v in range(n): N=A[v]; dod(bin(N).count('1'),sum(bin(A[i]&N).count('1') for i in range(n) if N>>i&1)//2)
print('E(d) co najmniej:',dict(sorted(E.items())))
for n in range(49,42,-1):
    o=[]
    for d in range(max(n-25,0),25):
        m=n-1-d; o.append((d,m,comb(m,2)+d*d-n*d/2,E[d]+E[m]))
    print(f'n={n}:',', '.join(f'({d},{m}) potrzeba E+E < {x:g}, jest >= {y}' for d,m,x,y in o if d>=m),'| wykluczone liczbami mozliwe:',all(y<x for _,_,x,y in o))
