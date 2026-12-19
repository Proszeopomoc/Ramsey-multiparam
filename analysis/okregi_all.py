import sys; sys.argv=['x']
exec(open('analysis/okregi_widmo.py').read().split("L=open('data/r55_42some.g6')")[0])
def cv(G,k):
    w,V=emb(G); P=V[:,:k]*np.sqrt(w[:k]); r=np.linalg.norm(P,axis=1); return r.std()/r.mean()
L=open('data/r55_42some.g6').read().split()
allg=[nx.convert_node_labels_to_integers(nx.from_graph6_bytes(s.encode())) for s in L]
ctrl=[nx.convert_node_labels_to_integers(nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=i,tries=50))) for i,G in enumerate(allg)]
a=np.array([cv(G,4) for G in allg]); c=np.array([cv(G,4) for G in ctrl])
print(f"all 328 (5,5,42): 4D shell thickness real mean {a.mean():.3f} (min {a.min():.3f}, max {a.max():.3f}); random mean {c.mean():.3f} (min {c.min():.3f})")
print("real graphs thinner than the thinnest random one:", int((a<c.min()).sum()),"of 328")
