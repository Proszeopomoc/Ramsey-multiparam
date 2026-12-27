# Górne oszacowanie U minimalnej liczby jednokolorowych K4 w kolorowaniu K43:
# bierzemy graf (5,5,42), dokładamy wierzchołek i wybieramy kolory jego krawędzi (lokalne przeszukiwanie),
# żeby nowych jednokolorowych K4 było jak najmniej. Nowe K4 = czerwone trójkąty po stronie x=1 + niebieskie po x=0.
import numpy as np, networkx as nx
G=[nx.to_numpy_array(nx.from_graph6_bytes(l.strip()),dtype=np.int64) for l in open('/home/claude/ramsey-multiparam/data/r55_42some.g6','rb') if l.strip()]
L=[l.split('|')[0].split() for l in open('/tmp/troj/r55.txt')]
k4=[int(a[3])+int(a[8]) for a in L]
rng=np.random.default_rng(0)
def tri(A,S): B=A[np.ix_(S,S)]; return int(np.trace(B@B@B))//6
best=10**9
for gi,R in enumerate(G):
    B=1-R-np.eye(42,dtype=np.int64)
    # wkład wierzchołka u: czerwone krawędzie wewnątrz strony czerwonej (dla trójkątów przez u)
    bestg=10**9
    for rs in range(8):
        x=rng.integers(0,2,42).astype(bool)
        def cost(x): S=np.where(x)[0];T=np.where(~x)[0]; return tri(R,S)+tri(B,T)
        c=cost(x); imp=True
        while imp:
            imp=False
            for u in rng.permutation(42):
                x[u]=~x[u]; c2=cost(x)
                if c2<c: c=c2; imp=True
                else: x[u]=~x[u]
        bestg=min(bestg,c)
    tot=k4[gi]+bestg
    if tot<best: best=tot; print('graf',gi+1,'K4 w grafie',k4[gi],'+ nowe',bestg,'= U ≤',tot,flush=True)
    if gi>=60: break
print('U ≤',best)
