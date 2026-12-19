# Picture: 4D "both colours" embedding of a real (5,5,42) graph vs a random one,
# shown as two 2D planes (dims 1-2 and 3-4) and the radius of each point in 4D.
import sys; sys.argv=['x']
exec(open('analysis/okregi_widmo.py').read().split("L=open('data/r55_42some.g6')")[0])
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
L=open('data/r55_42some.g6').read().split()
G=nx.convert_node_labels_to_integers(nx.from_graph6_bytes(L[0].encode()))
H=nx.convert_node_labels_to_integers(nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=0,tries=50)))
fig,ax=plt.subplots(2,3,figsize=(13,8.5))
for row,(g,title) in enumerate([(G,'Prawdziwy graf R(5,5), 42 punkty'),(H,'Losowy graf, te same stopnie')]):
    w,V=emb(g); P=V[:,:4]*np.sqrt(w[:4]); r=np.linalg.norm(P,axis=1); R=r.mean()
    for j,(a,b) in enumerate([(0,1),(2,3)]):
        x=ax[row,j]; x.scatter(P[:,a],P[:,b],s=28,color='#c0392b' if row==0 else '#7f8c8d')
        x.set_aspect('equal'); x.set_title(f'{title}\nwymiary {a+1}-{b+1}',fontsize=10)
        x.set_xticks([]); x.set_yticks([])
    x=ax[row,2]; x.hist(r/R,bins=20,range=(0,1.6),color='#c0392b' if row==0 else '#7f8c8d')
    x.set_title(f'Odległość od środka w 4D\n(grubość powłoki {r.std()/R:.2f})',fontsize=10); x.set_xlabel('promień / średni promień')
plt.tight_layout(); plt.savefig('results/okregi_4d.png',dpi=110)
