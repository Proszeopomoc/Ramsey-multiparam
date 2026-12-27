import numpy as np, networkx as nx
G=[nx.to_numpy_array(nx.from_graph6_bytes(l.strip())) for l in open('/home/claude/ramsey-multiparam/data/r55_42some.g6','rb') if l.strip()]
n=42; S=lambda A:A-(1-A-np.eye(n))
def ordered(A):
    M=S(A); w,v=np.linalg.eigh(M); o=np.argsort(np.arctan2(v[:,-1],v[:,-2])); return M[np.ix_(o,o)]
D=np.array([[min(abs(i-j),n-abs(i-j)) for j in range(n)] for i in range(n)])
iu=np.triu_indices(n,1)
def frac(M):
    p=np.array([M[D==d].mean() for d in range(1,22)]); pred=np.sign(p[D[iu]-1]); return (pred==M[iu]).mean()
rng=np.random.default_rng(3)
def rnd():
    A=np.triu((rng.random((n,n))<0.5).astype(float),1);return A+A.T
f=[frac(ordered(A)) for A in G]; r=[frac(ordered(rnd())) for _ in range(328)]
print('zgodność z zegarem: (5,5,42)',np.round([min(f),np.mean(f),max(f)],3),' losowe',np.round([min(r),np.mean(r),max(r)],3))
