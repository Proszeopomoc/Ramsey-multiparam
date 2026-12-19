import numpy as np, networkx as nx, sys, json
path=sys.argv[1]
def dim_at_dmax(M):
    n=len(M); J=np.ones((n,n)); I=np.eye(n); H=I-J/n
    def B(d): return -0.5*H@(M+(J-I-M)*d*d)@H
    ok=lambda d: np.linalg.eigvalsh(B(d)).min()>-1e-9
    if not ok(1.0+1e-9): return None,None
    lo,hi=1.0,3.0
    for _ in range(80):
        mid=(lo+hi)/2
        (lo:=mid) if ok(mid) else (hi:=mid)
    ev=np.linalg.eigvalsh(B(lo)); return lo,int((ev>1e-7*ev.max()).sum())
rows=[]
for k,line in enumerate(open(path)):
    G=nx.from_graph6_bytes(line.strip().encode()); n=G.number_of_nodes()
    A=nx.to_numpy_array(G,nodelist=range(n)).astype(int)
    for col,M in (('src',A),('comp',1-np.eye(n,dtype=int)-A)):
        H=nx.from_numpy_array(M); om=max(len(c) for c in nx.find_cliques(H))
        w=np.linalg.eigvalsh(M); d,dim=dim_at_dmax(M.astype(float))
        deg=M.sum(1)
        rows.append(dict(idx=k,color=col,n=n,clique=om,deg_min=int(deg.min()),deg_max=int(deg.max()),lam_min=float(w.min()),lam_min_mult=int(np.isclose(w,w.min(),atol=1e-6).sum()),d_max=d,dim=dim))
json.dump(rows,open('r55_wymiary.json','w'),indent=0)
dims=[r['dim'] for r in rows]; ds=[r['d_max'] for r in rows]
print('grafow',len(rows),' max klika',max(r['clique'] for r in rows))
print('wymiar: min',min(dims),'max',max(dims),' rozklad',{d:dims.count(d) for d in sorted(set(dims))})
print('d_max: min %.4f max %.4f'%(min(ds),max(ds)))
print('regularne',sum(r['deg_min']==r['deg_max'] for r in rows))
