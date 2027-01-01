#!/usr/bin/env python3
"""Claude, 1.01.2027: granica GPT z profili (P' <= suma P_A P_B) przeliczona niezaleznie na ulamkach."""
from fractions import Fraction as F
def czyt(p,k):
    d={}
    for l in open(p): a=list(map(int,l.split())); d.setdefault(a[0],[]).append(a[1:1+k])
    return d
A=czyt('prof35.txt',4); B=czyt('prof44.txt',6); A.setdefault(0,[[1,0,0,0]]);A.setdefault(1,[[1,1,0,0]]);A.setdefault(2,[[1,2,1,0]]); print('rozmiary z niezerowym profilem (3,5):',sorted(A),'(4,4):',sorted(B))
def mul(p,q):
    r=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): r[i+j]+=x*y
    return r
def front(L):
    L=sorted(set(map(tuple,L)),key=lambda p:-sum(p)); o=[]
    for p in L:
        if not any(all(x>=y for x,y in zip(q,p)) for q in o): o.append(p)
    return o
C={}
for n in range(18,25):
    L=[]
    for d in range(max(0,n-17),13):
        for a in A.get(d,[]):
            for b in B.get(n-1-d,[]): q=mul(a,b); L.append([F(1)]+[n*c/(i+1) for i,c in enumerate(q)])
    C[n]=front(L); print('n',n,'wielomianow',len(C[n]),flush=True)
naj=0
for d in (17,18,19,20):
    m=F(0)
    for p in C.get(d,[]):
        for q in C.get(41-d,[]): m=max(m,sum(c/(i+1) for i,c in enumerate(mul(p,q))))
    w=1+42*m; naj=max(naj,w); print(d,41-d,int(w),w)
print('GRANICA',int(naj),'zgodna z GPT:',int(naj)==2077509117)
