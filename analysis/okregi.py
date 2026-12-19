# Concentric rings (shells) around the centre of a drawing, in 2D and 3D,
# for the red graph alone, the blue graph alone, and both colours together
# (rigid distances: red = 1, blue = b; classical MDS). Real (5,5,42) vs random
# graphs with identical degrees. 30 graphs each.
import networkx as nx, numpy as np
def kmeans1d(x,k):
    x=np.sort(x); n=len(x)
    # exact 1D k-means by dynamic programming
    pre=np.concatenate([[0],np.cumsum(x)]); pre2=np.concatenate([[0],np.cumsum(x*x)])
    cost=lambda i,j:(pre2[j]-pre2[i])-(pre[j]-pre[i])**2/(j-i)
    D=np.full((k+1,n+1),np.inf); D[0,0]=0
    for c in range(1,k+1):
        for j in range(1,n+1):
            if j>=c: D[c,j]=min(D[c-1,i]+cost(i,j) for i in range(c-1,j))
    return 1-D[k,n]/cost(0,n)
def positions(G,mode,dim,seed):
    n=G.number_of_nodes()
    if mode=='red':  return np.array(list(nx.spring_layout(G,dim=dim,seed=seed,iterations=300).values()))
    if mode=='blue': H=nx.complement(G); return np.array([nx.spring_layout(H,dim=dim,seed=seed,iterations=300)[v] for v in G])
    A=nx.to_numpy_array(G); J=np.eye(n)-1/n
    mu=np.linalg.eigvalsh(J@A@J).min(); b2=abs(mu)/(abs(mu)-1)
    D2=np.where(A>0,1.0,b2); np.fill_diagonal(D2,0); Gm=-0.5*J@D2@J
    w,V=np.linalg.eigh(Gm); idx=np.argsort(w)[::-1][:dim]
    return V[:,idx]*np.sqrt(np.maximum(w[idx],0))
def measure(G,mode,dim,seed):
    P=positions(G,mode,dim,seed); r=np.linalg.norm(P-P.mean(0),axis=1); r=r/r.max()
    H=G if mode!='blue' else nx.complement(G)
    deg=np.array([H.degree(v) for v in G])
    inner=(r<0.4).sum()/len(r)/(0.4**dim)          # point density in the inner ball vs uniform
    return kmeans1d(r,3), inner, np.corrcoef(r,deg)[0,1] if deg.std()>0 else 0
L=open('data/r55_42some.g6').read().split()
real=[nx.convert_node_labels_to_integers(nx.from_graph6_bytes(s.encode())) for s in L[:30]]
rand=[nx.convert_node_labels_to_integers(nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=i,tries=50))) for i,G in enumerate(real)]
print("mode  dim | rings (k=3 fit, 1=perfect rings)   inner density (1=uniform)   corr(radius,degree)")
print("          |   real     random                    real   random               real   random")
for mode in ['red','blue','both']:
    for dim in [2,3]:
        R=np.array([measure(G,mode,dim,i) for i,G in enumerate(real)]).mean(0)
        Q=np.array([measure(G,mode,dim,i) for i,G in enumerate(rand)]).mean(0)
        print(f"{mode:5s} {dim}D  |   {R[0]:.3f}    {Q[0]:.3f}                     {R[1]:.2f}    {Q[1]:.2f}                {R[2]:+.2f}   {Q[2]:+.2f}",flush=True)
