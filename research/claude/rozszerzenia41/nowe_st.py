# Domknięcie katalogu: czy każde rozszerzenie (usuń wierzchołek, dołóż wierzchołek) jest izomorficzne z grafem z katalogu?
import sys, pynauty
kat_file,ext_file,komp=sys.argv[1],sys.argv[2],sys.argv[3]=='1'
L=[l.strip() for l in open(kat_file) if l.strip()]
def dec(s):
    n=ord(s[0])-63;bits=[]
    for ch in s[1:]:
        v=ord(ch)-63;bits+=[(v>>k)&1 for k in range(5,-1,-1)]
    A=[[0]*n for _ in range(n)];k=0
    for j in range(1,n):
        for i in range(j):A[i][j]=A[j][i]=bits[k];k+=1
    return A
def canon(A):
    n=len(A);return pynauty.certificate(pynauty.Graph(n,adjacency_dict={i:[j for j in range(n) if A[i][j]] for i in range(n)}))
G=[dec(s) for s in L];n=len(G[0])
kat={canon(A) for A in G}
if komp: kat|={canon([[0 if i==j else 1-A[i][j] for j in range(n)] for i in range(n)]) for A in G}
nowe=set();ile=0
for line in open(ext_file):
    _,g,d,m=line.split();A=G[int(g)-1];d=int(d);m=int(m,16);ids=[i for i in range(n) if i!=d]
    B=[[A[ids[a]][ids[b]] if a<n-1 and b<n-1 else 0 for b in range(n)] for a in range(n)]
    for a in range(n-1):B[a][n-1]=B[n-1][a]=(m>>a)&1
    c=canon(B);ile+=1
    if c not in kat:nowe.add(c)
print(f'{kat_file.split("/")[-1]}: katalog {len(kat)} klas, rozszerzeń {ile}, nowych spoza katalogu: {len(nowe)}')
