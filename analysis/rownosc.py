# Turning "no clumps / evenness" into numbers. Candidate measures (red graph A, n vertices):
#  lam2  = second eigenvalue / first   (clumps/communities make it large)
#  lmin  = |smallest eigenvalue| / first (two-sided clumps, near-bipartite)
#  cvR   = spread (std/mean) of common neighbours over red pairs
#  cvB   = spread of common neighbours over blue pairs
#  w4    = sum of 4th powers of nontrivial eigenvalues / n / d^2 (4-cycle excess, = codegree variance)
import networkx as nx, numpy as np, random, itertools
def meas(G):
    A=nx.to_numpy_array(G); ev=np.sort(np.linalg.eigvalsh(A))[::-1]; d=ev[0]; n=len(A)
    C=A@A; iu=np.triu_indices(n,1); red=A[iu]>0
    c=C[iu]; cvR=c[red].std()/c[red].mean(); cvB=c[~red].std()/c[~red].mean()
    w4=(ev[1:]**4).sum()/n/d**2
    return ev[1]/d, abs(ev[-1])/d, cvR, cvB, w4
def circ(n,S): return nx.Graph([(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%n in S or (i-j)%n in S])
def ctrl(Gs): return [nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=i,tries=50)) for i,G in enumerate(Gs)]
def load(f,k=None):
    L=open(f).read().split()
    if k: random.seed(3); L=random.sample(L,min(k,len(L)))
    return [nx.from_graph6_bytes(s.encode()) for s in L]
fams=[('(3,6,17)',load('data/r36_17.g6')),('(3,7,22)',load('data/r37_22.g6')),
      ('(4,5,24)',load('data/r45_24.g6',300)),('(4,6,35)',load('data/r46_35some.g6')),('(5,5,42)',load('data/r55_42some.g6'))]
print("family   |  lam2/d       |  |lmin|/d     |  spread codeg red pairs | spread codeg blue pairs |  4th-moment")
print("         | real  random  | real  random  | real  random            | real  random            | real  random")
for name,Gs in fams:
    R=np.array([meas(G) for G in Gs]); Q=np.array([meas(G) for G in ctrl(Gs)])
    sep=[ (R[:,j].max()<Q[:,j].min()) or (R[:,j].min()>Q[:,j].max()) for j in range(5)]
    print(f"{name:9s}| "+" | ".join(f"{R[:,j].mean():.3f} {Q[:,j].mean():.3f}{' *' if sep[j] else '  '}" for j in range(5)),flush=True)
print("* = every real graph is on one side of every random graph (complete separation)")
