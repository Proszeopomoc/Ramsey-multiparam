# Equal spacings: red edge = distance 1, blue edge = distance b (exact two-distance set).
# In full dimension no two vertices can coincide (every pair is exactly 1 or b apart).
# Question: when squeezed into 3D, do vertices start to overlap, and does that differ
# between real critical graphs and random graphs with the same degrees?
import networkx as nx, numpy as np, random, json
def embed(G):
    n=G.number_of_nodes(); A=nx.to_numpy_array(G); J=np.eye(n)-1/n
    mu=np.linalg.eigvalsh(J@A@J).min(); b2=abs(mu)/(abs(mu)-1)   # smallest b^2 that embeds
    D2=np.where(A>0,1.0,b2); np.fill_diagonal(D2,0); B=-0.5*J@D2@J
    w,V=np.linalg.eigh(B); o=np.argsort(w)[::-1]
    return np.maximum(w[o],0),V[:,o],np.sqrt(b2)
def squeeze(G,k):
    w,V,b=embed(G); P=V[:,:k]*np.sqrt(w[:k]); n=len(P)
    d=np.sqrt(((P[:,None,:]-P[None,:,:])**2).sum(-1))
    iu=np.triu_indices(n,1); dd=d[iu]
    A=nx.to_numpy_array(G)[iu]>0
    # true spacing is 1 for red, b for blue; measure how far 3D is from that
    true=np.where(A,1.0,b)
    return dd.min()/true.min(), np.abs(dd-true).mean()/true.mean(), b, (w[:k].sum()/w.sum())
def circ(n,S): return nx.Graph([(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%n in S or (i-j)%n in S])
def load(f,k=None):
    L=open(f).read().split()
    if k: random.seed(7); L=random.sample(L,min(k,len(L)))
    return [nx.convert_node_labels_to_integers(nx.from_graph6_bytes(s.encode())) for s in L]
def ctrl(Gs): return [nx.convert_node_labels_to_integers(nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=i,tries=50))) for i,G in enumerate(Gs)]
fams=[('(3,5) n=13',[circ(13,{1,5,8,12})]),('(4,4) n=17',[circ(17,{1,2,4,8,9,13,15,16})]),
      ('(3,6) n=17',load('data/r36_17.g6')),('(3,7) n=22',load('data/r37_22.g6',25)),
      ('(4,5) n=24',load('data/r45_24.g6',25)),('(4,6) n=35',load('data/r46_35some.g6',25)),
      ('(5,5) n=42',load('data/r55_42some.g6',25))]
out=[]
def say(x): print(x,flush=True); out.append(x)
say("Equal spacings (red = 1, blue = b). Squeezed into 3D:")
say("family      |  b   | closest pair as share of true spacing | avg distortion | space kept in 3D   (real / random)")
for name,Gs in fams:
    R=np.array([squeeze(G,3) for G in Gs]).mean(0); Q=np.array([squeeze(G,3) for G in ctrl(Gs)]).mean(0)
    say(f"{name:11s} | {R[2]:.2f} | {R[0]:.3f} / {Q[0]:.3f}                         | {R[1]:.3f} / {Q[1]:.3f}    | {100*R[3]:4.1f}% / {100*Q[3]:4.1f}%")
say("\nMinimal dimension needed for exact equal spacings (no distortion at all):")
for name,Gs in fams:
    G=Gs[0]; w,_,b=embed(G); d=int((w>1e-9*w.max()).sum())
    H=ctrl([G])[0]; w2,_,_=embed(H); d2=int((w2>1e-9*w2.max()).sum())
    say(f"  {name:11s} needs {d:2d} dimensions (random: {d2:2d}), n-1 = {G.number_of_nodes()-1}")
open('results/rowne_odstepy.txt','w').write("\n".join(out)+"\n")
