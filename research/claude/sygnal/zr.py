import numpy as np, networkx as nx
rng=np.random.default_rng(3)
def rS(M):
    w=np.sort(np.linalg.eigvalsh(M)); s=np.diff(w); a,b=s[:-1],s[1:]; m=np.maximum(a,b); ok=m>1e-9
    return np.mean(np.minimum(a,b)[ok]/m[ok])
def seidel(A): n=len(A); return A-(1-A-np.eye(n))
def load(f): return [nx.to_numpy_array(nx.from_graph6_bytes(l.strip())) for l in open(f,'rb') if l.strip()]
D='/home/claude/ramsey-multiparam/data/'
# 1) uniwersalność: inne rodziny Ramseya
for name,f in [('(3,6) n=17','r36_17.g6'),('(3,7) n=22','r37_22.g6'),('(4,4) n=17','r44_17.g6'),('(4,6) n=35','r46_35some.g6'),('(5,5) n=42','r55_42some.g6')]:
    G=load(D+f); n=len(G[0]); e=np.mean([rS(seidel(A)) for A in G])
    # losowe o tej samej gęstości krawędzi
    p=np.mean([A.sum()/(n*(n-1)) for A in G])
    rr=[]
    for _ in range(300):
        A=np.triu((rng.random((n,n))<p).astype(float),1); A=A+A.T; rr.append(rS(seidel(A)))
    print(f'{name}: grafów {len(G)}, <r> = {e:.3f}, losowe o tej gęstości {np.mean(rr):.3f}')
import subprocess
S45=load('/tmp/r45/s2000.g6')[:400]; print(f'(4,5) n=24 (400 z pełnego katalogu): <r> = {np.mean([rS(seidel(A)) for A in S45]):.3f}')
# 2) zegar z błędami: cyrkulant na 42 + k zmienionych krawędzi — przy jakim k <r> = 0,457?
n=42; S={1,7,8,11,12,13,14,17,18,20}  # najlepszy zegar na 42 (168 złych K5)
C=np.array([[1.0 if i!=j and min(abs(i-j),n-abs(i-j)) in S else 0 for j in range(n)] for i in range(n)])
iu=np.triu_indices(n,1)
for frac in [0,0.02,0.05,0.08,0.10,0.15,0.25,0.5]:
    vals=[]
    for _ in range(200):
        A=C.copy(); k=int(frac*861); idx=rng.choice(861,k,replace=False)
        for t in idx: i,j=iu[0][t],iu[1][t]; A[i,j]=A[j,i]=1-A[i,j]
        vals.append(rS(seidel(A)))
    print(f'zegar na 42 + {frac*100:.0f}% zmienionych krawędzi: <r> = {np.mean(vals):.3f}')
# 3) nakładanie m niezależnych widm GOE (sektory)
for m in [1,2,3,4,6]:
    vals=[]
    for _ in range(300):
        w=[]
        for b in np.array_split(np.arange(42),m):
            k=len(b); X=rng.normal(size=(k,k)); H=(X+X.T)/2; w+=list(np.linalg.eigvalsh(H)/np.sqrt(k))
        w=np.sort(w); s=np.diff(w); a,c=s[:-1],s[1:]; mm=np.maximum(a,c); vals.append(np.mean(np.minimum(a,c)/mm))
    print(f'nałożenie {m} niezależnych widm losowych: <r> = {np.mean(vals):.3f}')
