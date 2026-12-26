# Czy któreś z 18 500 rozszerzeń (graf na 42 wierzchołkach) jest NOWYM grafem (5,5,42) spoza katalogu?
# Porównanie przez kanoniczną postać (pynauty jeśli jest, inaczej niezmienniki + networkx VF2).
import sys, collections, itertools
L=[l.strip() for l in open('/home/claude/ramsey-multiparam/data/r55_42some.g6') if l.strip()]
def dec(s):
    n=ord(s[0])-63;bits=[]
    for ch in s[1:]:
        v=ord(ch)-63;bits+=[(v>>k)&1 for k in range(5,-1,-1)]
    A=[[0]*n for _ in range(n)];k=0
    for j in range(1,n):
        for i in range(j):A[i][j]=A[j][i]=bits[k];k+=1
    return A
try:
    import pynauty
    def canon(A):
        n=len(A);g=pynauty.Graph(n,adjacency_dict={i:[j for j in range(n) if A[i][j]] for i in range(n)})
        return pynauty.certificate(g)
except ImportError:
    canon=None
print('pynauty:',canon is not None)
kat=set()
for s in L:
    A=dec(s);kat.add(canon(A));kat.add(canon([[0 if i==j else 1-A[i][j] for j in range(42)] for i in range(42)]))
print('kanonicznych w katalogu (z dopełnieniami):',len(kat))
nowe=0;tryw=0;seen=set()
for line in open('ext.txt'):
    _,g,d,m=line.split();g=int(g)-1;d=int(d);m=int(m,16)
    A=dec(L[g]);ids=[i for i in range(42) if i!=d]
    B=[[0]*42 for _ in range(42)]
    for a in range(41):
        for b in range(41):B[a][b]=A[ids[a]][ids[b]]
    for a in range(41):B[a][41]=B[41][a]=(m>>a)&1
    c=canon(B)
    if c not in kat:
        if c not in seen: seen.add(c); nowe+=1; print('NOWY graf (5,5,42)? graf',g+1,'usunięty',d)
print('rozszerzeń:',sum(1 for _ in open('ext.txt')),'nowych (spoza katalogu):',nowe)
