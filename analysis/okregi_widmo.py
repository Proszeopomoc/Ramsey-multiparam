# Why is the 3D two-distance picture of real (5,5,42) graphs hollow?
# Share of the embedding's spread carried by the top k directions, and inner density per dimension.
import networkx as nx, numpy as np
def emb(G):
    n=G.number_of_nodes(); A=nx.to_numpy_array(G); J=np.eye(n)-1/n
    mu=np.linalg.eigvalsh(J@A@J).min(); b2=abs(mu)/(abs(mu)-1)
    D2=np.where(A>0,1.0,b2); np.fill_diagonal(D2,0); Gm=-0.5*J@D2@J
    w,V=np.linalg.eigh(Gm); o=np.argsort(w)[::-1]; return np.maximum(w[o],0),V[:,o]
def stats(G,dims=(2,3,4,5,8)):
    w,V=emb(G); tot=w.sum(); out=[]
    for k in dims:
        P=V[:,:k]*np.sqrt(w[:k]); r=np.linalg.norm(P,axis=1); r/=r.max()
        out+= [w[:k].sum()/tot, (r<0.4).sum()/len(r)/(0.4**k)]
    return out
L=open('data/r55_42some.g6').read().split()
real=[nx.convert_node_labels_to_integers(nx.from_graph6_bytes(s.encode())) for s in L[:30]]
rand=[nx.convert_node_labels_to_integers(nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=i,tries=50))) for i,G in enumerate(real)]
R=np.mean([stats(G) for G in real],0); Q=np.mean([stats(G) for G in rand],0)
print("dims | share of spread in top dims (real / random) | points in inner ball, 1=uniform (real / random)")
for i,k in enumerate((2,3,4,5,8)):
    print(f" {k}D  |  {R[2*i]:.3f} / {Q[2*i]:.3f}                            |  {R[2*i+1]:.2f} / {Q[2*i+1]:.2f}")

# robustness: spread of radii (std/mean, smaller = thinner shell), no max-normalisation
def cv(G,k):
    w,V=emb(G); P=V[:,:k]*np.sqrt(w[:k]); r=np.linalg.norm(P,axis=1); return r.std()/r.mean()
import random
L45=open('data/r45_24.g6').read().split(); random.seed(2)
r45=[nx.convert_node_labels_to_integers(nx.from_graph6_bytes(s.encode())) for s in random.sample(L45,30)]
c45=[nx.convert_node_labels_to_integers(nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=i,tries=50))) for i,G in enumerate(r45)]
print("\nshell thickness std/mean of radius (smaller = thinner orbit shell)")
for name,A,B in [('(5,5,42)',real,rand),('(4,5,24)',r45,c45)]:
    print(name, ' '.join(f"{k}D: {np.mean([cv(G,k) for G in A]):.2f}/{np.mean([cv(G,k) for G in B]):.2f}" for k in (2,3,4,5,8)), "(real/random)")
