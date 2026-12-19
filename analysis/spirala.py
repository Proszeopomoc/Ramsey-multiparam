# Is the dense centre of a drawn (5,5,42) graph a property of the graph or of the drawing?
# Same layout algorithm on real graphs and on random graphs with identical degrees.
import networkx as nx, numpy as np, random
def profile(G, seed):
    pos=nx.spring_layout(G,seed=seed,iterations=300)
    P=np.array([pos[v] for v in G]); c=P.mean(0); r=np.linalg.norm(P-c,axis=1); r/=r.max()
    deg=np.array([G.degree(v) for v in G])
    corr=np.corrcoef(r,deg)[0,1]
    # edge "ink" per ring: sample points along every edge, histogram by radius, per unit area
    pts=[]
    for u,v in G.edges():
        a,b=np.array(pos[u])-c,np.array(pos[v])-c
        for t in np.linspace(0,1,21): pts.append(np.linalg.norm(a+(b-a)*t))
    pts=np.array(pts)/np.linalg.norm(P-c,axis=1).max()
    bins=np.linspace(0,1,6); h,_=np.histogram(pts,bins); area=np.pi*(bins[1:]**2-bins[:-1]**2)
    dens=h/area; return corr, dens/dens.mean()
L=open('data/r55_42some.g6').read().split()
real=[nx.from_graph6_bytes(s.encode()) for s in L[:30]]
rand=[nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=i,tries=50)) for i,G in enumerate(real)]
for tag,Gs in [('real (5,5,42)',real),('random, same degrees',rand)]:
    C=[];D=[]
    for i,G in enumerate(Gs):
        c,d=profile(G,i); C.append(c); D.append(d)
    D=np.mean(D,0)
    print(f"{tag:22s} corr(radius, degree) = {np.mean(C):+.2f}   edge density by ring (centre -> edge): {np.round(D,2)}")
