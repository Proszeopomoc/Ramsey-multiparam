# Inscribing graphs into figures: sphere, torus, cube corners, clusters (polytope
# vertices), regular polygon. Embedding: both colours with rigid distances
# (red = 1, blue = b), top-k directions. Real graphs vs degree-matched random.
import networkx as nx, numpy as np, random
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
def emb(G,k=4):
    n=G.number_of_nodes(); A=nx.to_numpy_array(G); J=np.eye(n)-1/n
    mu=np.linalg.eigvalsh(J@A@J).min(); b2=abs(mu)/(abs(mu)-1)
    D2=np.where(A>0,1.0,b2); np.fill_diagonal(D2,0); Gm=-0.5*J@D2@J
    w,V=np.linalg.eigh(Gm); o=np.argsort(w)[::-1][:k]; return V[:,o]*np.sqrt(np.maximum(w[o],0))
def cv(x): return x.std()/x.mean()
def tests(G):
    P=emb(G,4); r=np.linalg.norm(P,axis=1)
    sphere=cv(r)
    torus=(cv(np.linalg.norm(P[:,:2],axis=1))+cv(np.linalg.norm(P[:,2:4],axis=1)))/2
    def sarle(x):
        x=(x-x.mean())/x.std(); s=(x**3).mean(); k=(x**4).mean(); return (s*s+1)/k
    cube=np.mean([sarle(P[:,j]) for j in range(4)])          # > 0.555 suggests two-valued coords
    sil=max(silhouette_score(P,KMeans(k,n_init=5,random_state=0).fit_predict(P)) for k in range(2,9))
    ang=np.sort(np.arctan2(P[:,1],P[:,0])); gaps=np.diff(np.concatenate([ang,[ang[0]+2*np.pi]]))
    polygon=cv(gaps)
    return sphere,torus,cube,sil,polygon
def circ(n,S): return nx.Graph([(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%n in S or (i-j)%n in S])
def ctrl(Gs): return [nx.convert_node_labels_to_integers(nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=i,tries=50))) for i,G in enumerate(Gs)]
def load(f,k=None):
    L=open(f).read().split()
    if k: random.seed(3); L=random.sample(L,min(k,len(L)))
    return [nx.convert_node_labels_to_integers(nx.from_graph6_bytes(s.encode())) for s in L]
fams=[('C13 (3,5)',[circ(13,{1,5,8,12})]),('Paley17 (4,4)',[circ(17,{1,2,4,8,9,13,15,16})]),
      ('(3,6,17)',load('data/r36_17.g6')),('(3,7,22)',load('data/r37_22.g6',60)),
      ('(4,5,24)',load('data/r45_24.g6',60)),('(4,6,35)',load('data/r46_35some.g6')),
      ('(5,5,42)',load('data/r55_42some.g6'))]
names=['sphere (thin=0)','torus (thin=0)','cube corners (>0.56)','clusters (silhouette)','regular polygon (0)']
print("family      kind   | "+" | ".join(names))
for name,Gs in fams:
    for tag,GG in [('real',Gs),('random',ctrl(Gs))]:
        T=np.array([tests(G) for G in GG]).mean(0)
        print(f"{name:13s} {tag:6s} | "+" | ".join(f"{t:.2f}" for t in T),flush=True)
