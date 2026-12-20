# 3D picture: each vertex placed so that distances in 3D follow how differently two
# vertices are coloured towards the rest (classical MDS). Real (5,5,42) vs random.
import networkx as nx, numpy as np, json
def dmat(G):
    A=nx.to_numpy_array(G); n=len(A); D=np.zeros((n,n))
    for u in range(n):
        for v in range(u+1,n):
            m=np.ones(n,bool); m[[u,v]]=False
            D[u,v]=D[v,u]=(A[u,m]!=A[v,m]).mean()
    return D
def mds3(D):
    n=len(D); J=np.eye(n)-1/n; B=-0.5*J@(D**2)@J
    w,V=np.linalg.eigh(B); o=np.argsort(w)[::-1][:3]
    return V[:,o]*np.sqrt(np.maximum(w[o],0))
def pack(G,label):
    D=dmat(G); P=mds3(D); n=len(D)
    pairs=sorted(((D[u,v],u,v) for u in range(n) for v in range(u+1,n)))[:8]
    return dict(label=label,pts=P.round(4).tolist(),close=[[u,v,round(d,3)] for d,u,v in pairs],
                mind=round(pairs[0][0],3))
L=open('data/r55_42some.g6').read().split()
G=nx.from_graph6_bytes(L[0].encode())
H=nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=0,tries=50))
P17=nx.Graph([(i,j) for i in range(17) for j in range(i+1,17) if (j-i)%17 in {1,2,4,8,9,13,15,16}])
data=[pack(G,'Prawdziwy graf R(5,5), 42 punkty'),pack(H,'Losowy graf, te same stopnie'),pack(P17,'Paley 17, R(4,4)')]
json.dump(data,open('results/nakladanie3d.json','w'))
for d in data: print(d['label'],'closest pair distance',d['mind'])
