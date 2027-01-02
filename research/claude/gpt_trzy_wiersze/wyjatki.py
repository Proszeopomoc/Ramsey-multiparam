"""Sprawdzenie zrzutow GPT z 2.01.2027: regula rzedu i dwa wyjatki."""
import numpy as np, itertools
from sympy import Matrix
L=open('../../../data/r55_42some.g6').read().split()
def cz(l):
    n=ord(l[0])-63;b=[(ord(c)-63)>>(5-i)&1 for c in l[1:] for i in range(6)];A=np.zeros((n,n),int);k=0
    for j in range(1,n):
        for i in range(j):A[i,j]=A[j,i]=b[k];k+=1
    return A
zl=[]
for y in range(36,41):
    for c in range(59,86):
        for r in (102,103,130,160):
            M=Matrix([[1,1,1,1,1,1],[1,2,3,4,5,6],[1,3,6,9,14,18],[1,4,9,18,25,y],[1,5,14,25,43,c],[1,6,18,y,c,r]]);zl.append((M.rank(),2*c==82+y,y,c))
print('rzad 5 dokladnie gdy 2R56=82+R46:',all((rk==5)==w for rk,w,_,_ in zl),'inaczej rzad',{rk for rk,w,_,_ in zl if not w},'pary',sorted({(y,c) for rk,w,y,c in zl if w}))
for g,t in ((42,(13,24,32)),(272,(10,22,34))):
    for dg in (0,1):
        for dv in (0,1):
            if g-dg>=328: continue
            A=cz(L[g-dg]);v=[x-dv for x in t];k={A[a,b] for a,b in itertools.combinations(v,2)}
            if len(k)==1:
                k=k.pop();w=[x for x in range(42) if x not in v and all(A[x,a]==k for a in v)];print('graf',g,'numeracja od',dg,'wierzcholki od',dv,'trojkat koloru',k,'wspolnych',len(w))
print('--- wyjatki, graf numerowany od 1, wierzcholki od 0')
for g,t in ((42,(13,24,32)),(272,(10,22,34))):
    A=cz(L[g-1]);k=A[t[0],t[1]];print('graf',g,'wspolni sasiedzi trojkata:',[x for x in range(42) if x not in t and all(A[x,a]==k for a in t)])
from collections import Counter
H=Counter()
for l in L:
    A=cz(l)
    for B in (A,1-A-np.eye(42,dtype=int)):
        for i in range(42):
            for j in np.nonzero(B[i])[0]:
                if j>i:
                    w=B[i]*B[j];c=B@w
                    for q in np.nonzero(w)[0]:
                        if q>j:H[int(c[q])]+=1
print('trojkaty wg liczby wspolnych sasiadow, 328 pelnych grafow na 42:',sorted(H.items()))
