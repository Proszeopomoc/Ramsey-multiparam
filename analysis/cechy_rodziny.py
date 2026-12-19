import numpy as np, networkx as nx, pynauty, json, sys, os
D='data'
FAM=[('R(3,3)',3,3,None,5),('R(3,4)',3,4,'r34_8.g6',8),('R(3,5)',3,5,'r35_13.g6',13),('R(4,4)',4,4,'r44_17.g6',17),
     ('R(3,6)',3,6,'r36_17.g6',17),('R(3,7)',3,7,'r37_22.g6',22),('R(4,5)',4,5,'r45_24.g6',24),
     ('R(3,9)',3,9,'r39_35.g6',35),('R(4,6)*',4,6,'r46_35some.g6',35),('R(5,5)*',5,5,'r55_42some.g6',42)]
def aut(A):
    n=len(A); g=pynauty.Graph(n,adjacency_dict={i:[int(j) for j in np.nonzero(A[i])[0]] for i in range(n)})
    gen,grpsize1,grpsize2,orbits,norb=pynauty.autgrp(g); return grpsize1*10**grpsize2, norb
def twodist(M):
    n=len(M); J=np.ones((n,n)); I=np.eye(n); H=I-J/n
    B=lambda d: -0.5*H@(M+(J-I-M)*d*d)@H
    ok=lambda d: np.linalg.eigvalsh(B(d)).min()>-1e-9
    if not ok(1+1e-9): return np.nan,np.nan
    lo,hi=1.0,3.0
    for _ in range(60):
        m=(lo+hi)/2; lo,hi=(m,hi) if ok(m) else (lo,m)
    ev=np.linalg.eigvalsh(B(lo)); return lo,(ev>1e-7*ev.max()).sum()/(n-1)
def feats(A):
    n=len(A); deg=A.sum(1); p=deg.sum()/(n*(n-1)); Ac=1-np.eye(n)-A
    t=np.trace(A@A@A)/6; tc=np.trace(Ac@Ac@Ac)/6; N3=n*(n-1)*(n-2)/6
    # triangles per edge variance (lokalne zageszczenie)
    T=(A@A)*A; te=T[A==1]
    w=np.linalg.eigvalsh(A); wc=np.linalg.eigvalsh(Ac)
    g,norb=aut(A); dmax,dimf=twodist(A)
    # local: per-vertex red-neighbourhood density spread
    nd=[A[np.ix_(np.nonzero(A[i])[0],np.nonzero(A[i])[0])].sum()/max(1,deg[i]*(deg[i]-1)) for i in range(n)]
    return dict(gestosc=p, rozrzut_st=(deg.max()-deg.min())/(n-1), troj_cz=t/(N3*p**3), troj_nb=tc/(N3*(1-p)**3),
                tr_na_kraw_cv=te.std()/max(te.mean(),1e-9), lam_max=w[-1]/(n-1), lam_min=w[0]/np.sqrt(n), lam_min_nb=wc[0]/np.sqrt(n),
                luka_spektr=(w[-1]-w[-2])/(n-1), log_aut=np.log10(g), orbity=norb/n, wymiar_kul=dimf, odstep_kul=dmax, otocz_rozrzut=np.std(nd))
def load(fn,n,cap,rng):
    if fn is None: return [nx.to_numpy_array(nx.cycle_graph(5))]
    L=open(os.path.join(D,fn)).read().split()
    if len(L)>cap: L=[L[i] for i in rng.choice(len(L),cap,replace=False)]
    out=[]
    for l in L:
        A=nx.to_numpy_array(nx.from_graph6_bytes(l.encode()),nodelist=range(n)).astype(int); out.append(A)
        if fn.startswith('r55') or fn.startswith('r46'): pass
    return out
rng=np.random.default_rng(0); res={}
for name,s,t,fn,n in FAM:
    G=load(fn,n,int(sys.argv[1]) if len(sys.argv)>1 else 150,rng)
    if name.startswith('R(5,5)'): G=G+[1-np.eye(n,dtype=int)-A for A in G[:len(G)//2]]
    R=[feats(A) for A in G]
    C=[]
    for k in range(60):
        A=G[k%len(G)]; seq=[int(x) for x in A.sum(1)]
        try: C.append(feats(nx.to_numpy_array(nx.random_degree_sequence_graph(seq,seed=k,tries=300),nodelist=range(n)).astype(int)))
        except Exception: C.append(feats(nx.to_numpy_array(nx.gnp_random_graph(n,A.sum()/(n*(n-1)),seed=k)).astype(int)))
    z={}
    for key in R[0]:
        a=np.array([r[key] for r in R],float); b=np.array([c[key] for c in C],float)
        a=a[~np.isnan(a)]; b=b[~np.isnan(b)]
        z[key]=(float(a.mean()),float(b.mean()),float((a.mean()-b.mean())/(b.std()+1e-9)))
    res[name]=dict(n=n,count=len(G),z=z); print(name,'n=',n,'grafow',len(G),flush=True)
json.dump(res,open('cechy_rodziny.json','w'),indent=1)
keys=list(res[FAM[0][0]]['z'])
print('\nOdchylenie od losowych o tych samych stopniach (w odchyleniach standardowych; |z|>3 = wyrazna roznica)')
print(f'{"cecha":15s}'+''.join(f'{f[0]:>9s}' for f in FAM))
print(f'{"n":15s}'+''.join(f'{f[4]:>9d}' for f in FAM))
for key in keys:
    print(f'{key:15s}'+''.join(f'{res[f[0]]["z"][key][2]:9.1f}' for f in FAM))
