# Overlap of vertices: two vertices "overlap" when they are coloured the same towards
# almost all other vertices (near twins). Distance(u,v) = share of other vertices w
# with colour(u,w) != colour(v,w). 0 = perfect twins, 0.5 = typical random.
import networkx as nx, numpy as np, random
def dists(G):
    A=nx.to_numpy_array(G); n=len(A); D=[]
    for u in range(n):
        for v in range(u+1,n):
            m=np.ones(n,bool); m[[u,v]]=False
            D.append((A[u,m]!=A[v,m]).mean())
    return np.array(D)
def circ(n,S): return nx.Graph([(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%n in S or (i-j)%n in S])
def load(f,k=None):
    L=open(f).read().split()
    if k: random.seed(5); L=random.sample(L,min(k,len(L)))
    return [nx.from_graph6_bytes(s.encode()) for s in L]
def ctrl(Gs): return [nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=i,tries=50)) for i,G in enumerate(Gs)]
fams=[('(3,3) n=5',[circ(5,{1})]),('(3,4) n=8',load('data/r34_8.g6')),('(3,5) n=13',[circ(13,{1,5,8,12})]),
      ('(4,4) n=17',[circ(17,{1,2,4,8,9,13,15,16})]),('(3,6) n=17',load('data/r36_17.g6')),
      ('(3,7) n=22',load('data/r37_22.g6',40)),('(4,5) n=24',load('data/r45_24.g6',40)),
      ('(4,6) n=35',load('data/r46_35some.g6',40)),('(5,5) n=42',load('data/r55_42some.g6',40))]
print("family      | closest pair (min distance) | mean distance | pairs closer than 0.25   (real / random)")
out=[]
for name,Gs in fams:
    R=[dists(G) for G in Gs]; Q=[dists(G) for G in ctrl(Gs)]
    f=lambda L:(np.mean([d.min() for d in L]),np.mean([d.mean() for d in L]),np.mean([(d<0.25).mean() for d in L]))
    r,q=f(R),f(Q)
    line=f"{name:11s} | {r[0]:.3f} / {q[0]:.3f}               | {r[1]:.3f} / {q[1]:.3f} | {100*r[2]:5.2f}% / {100*q[2]:5.2f}%"
    print(line,flush=True); out.append(line)
open('results/nakladanie.txt','w').write("\n".join(out)+"\n")
