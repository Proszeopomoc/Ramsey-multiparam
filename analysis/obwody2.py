# Version 2: rigid distances (red = 1, blue = b), points embedded exactly in Euclidean
# space (two-distance set, b at the smallest value allowed -> minimal dimension).
# From a centre every point lies on one of two spheres (radius 1 or b). Inside a sphere
# pick a new centre -> smaller spheres, and so on. Measure how much space (affine
# dimension) each shell needs, relative to its number of points.
import numpy as np, networkx as nx, random, json, collections
def embed_b2(A):
    n=len(A); J=np.eye(n)-np.ones((n,n))/n
    mu=np.linalg.eigvalsh(J@A@J).min()
    return abs(mu)/(abs(mu)-1)
def dim_of(A,S,b2):
    S=list(S); k=len(S)
    if k<=1: return 0
    D2=np.where(A[np.ix_(S,S)]>0,1.0,b2); np.fill_diagonal(D2,0)
    J=np.eye(k)-np.ones((k,k))/k; G=-0.5*J@D2@J
    ev=np.linalg.eigvalsh(G); return int((ev>1e-7*max(1,ev.max())).sum())
def shells(G, depth=3, centres=5):
    n=G.number_of_nodes(); A=nx.to_numpy_array(G,nodelist=range(n)); b2=embed_b2(A)
    rows=collections.defaultdict(list)
    full=dim_of(A,range(n),b2); rows[('all',)].append(full/(n-1))
    rnd=random.Random(0)
    def rec(S,path,lev):
        if lev>depth or len(S)<3: return
        for v in rnd.sample(S,min(centres,len(S))):
            R=[u for u in S if u!=v and A[v,u]>0]; B=[u for u in S if u!=v and A[v,u]==0]
            for tag,T in (('R',R),('B',B)):
                if len(T)>=2: rows[path+(tag,)].append(dim_of(A,T,b2)/(len(T)-1))
            rec(R,path+('R',),lev+1)
    rec(list(range(n)),(),1)
    return {k:round(float(np.mean(v)),3) for k,v in rows.items()}, b2
def load(f,k):
    L=open(f).read().split(); random.seed(1)
    return [nx.convert_node_labels_to_integers(nx.from_graph6_bytes(s.encode())) for s in random.sample(L,min(k,len(L)))]
def control(Gs):
    return [nx.convert_node_labels_to_integers(nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=i,tries=50))) for i,G in enumerate(Gs)]
def circ(n,S): return nx.Graph([(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%n in S or (i-j)%n in S])
res={}
for name,Gs in [('C13 (3,5)',[circ(13,{1,5,8,12})]),('Paley17 (4,4)',[circ(17,{1,2,4,8,9,13,15,16})]),
                ('(4,5,24)',load('data/r45_24.g6',15)),('(5,5,42)',load('data/r55_42some.g6',15))]:
    for tag,GG in [('real',Gs),('random',control(Gs))]:
        acc=collections.defaultdict(list)
        for G in GG:
            r,_=shells(G)
            for k,v in r.items(): acc[k].append(v)
        summ={'/'.join(k):round(float(np.mean(v)),2) for k,v in sorted(acc.items(),key=lambda t:(len(t[0]),t[0]))}
        res[f"{name} {tag}"]=summ
        print(f"{name:14s} {tag:7s}", summ, flush=True)
json.dump(res,open('results/obwody_v2.json','w'),indent=1)
