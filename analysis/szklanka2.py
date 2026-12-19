import numpy as np, networkx as nx, sys
from scipy.optimize import minimize
DELTA=0.05
def penalty(X,A,Rc):
    n=len(X); D=X[:,None]-X[None]; d=np.sqrt((D**2).sum(-1)+1e-12)
    iu=np.triu_indices(n,1); a=A[iu]; dd=d[iu]
    viol=np.where(a==1,(dd-1)**2, np.maximum(0,1+DELTA-dd)**2)
    wall=np.maximum(0,np.linalg.norm(X,axis=1)-(Rc-0.5))**2
    return viol.sum()+wall.sum()
def fg(z,A,Rc,dim):
    X=z.reshape(-1,dim); n=len(X)
    D=X[:,None]-X[None]; d=np.sqrt((D**2).sum(-1)+1e-12)
    T=np.where(A==1,d-1,np.minimum(0,d-1-DELTA)); np.fill_diagonal(T,0)
    f=(T**2).sum()/2; g=2*((T/d)[:,:,None]*D).sum(1)
    r=np.linalg.norm(X,axis=1)+1e-12; w=np.maximum(0,r-(Rc-0.5))
    f+= (w**2).sum(); g+= (2*w/r)[:,None]*X
    return f,g.ravel()
def fill(A,Rc,dim=3,tries=6,seed=0):
    rng=np.random.default_rng(seed); n=len(A); X=np.zeros((0,dim))
    for k in range(1,n+1):
        Ak=A[:k,:k]; ok=False
        for t in range(tries):
            new=rng.normal(size=(1,dim))*Rc*0.5
            z0=np.vstack([X,new]) if t<tries//2 else rng.normal(size=(k,dim))*Rc*0.5
            r=minimize(fg,z0.ravel(),args=(Ak,Rc,dim),jac=True,method='L-BFGS-B',options={'maxiter':4000})
            if r.fun<1e-9: X=r.x.reshape(k,dim); ok=True; break
        if not ok: return k-1
    return n
def kclique_first(A,s=5):
    for k in range(5,len(A)+1):
        G=nx.from_numpy_array(A[:k,:k])
        if any(len(c)>=s for c in nx.find_cliques(G)): return k
    return None
L=open('data/r55_42some.g6').read().split()
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
idx=rng.choice(len(L),int(sys.argv[1]),replace=False)
DIM=int(sys.argv[4]) if len(sys.argv)>4 else 3
Rc=float(sys.argv[3]) if len(sys.argv)>3 else 10
res=[]
for j,i in enumerate(idx):
    A=nx.to_numpy_array(nx.from_graph6_bytes(L[i].encode()),nodelist=range(42))
    perm=rng.permutation(42); A=A[np.ix_(perm,perm)]
    C=nx.to_numpy_array(nx.random_degree_sequence_graph([int(x) for x in A.sum(1)],seed=int(i)+77,tries=500),nodelist=range(42))
    kr=fill(A,Rc,dim=DIM,seed=j); kc=fill(C,Rc,dim=DIM,seed=1000+j)
    res.append((kr,kc,kclique_first(C)))
    print(f'graf {j}: Ramsey miesci {kr:2d} kul | losowy {kc:2d} kul (pierwsza czerwona K5 w losowym przy {res[-1][2]})',flush=True)
a=np.array([r[0] for r in res]); b=np.array([r[1] for r in res])
print(f'SREDNIO: Ramsey {a.mean():.1f} (min {a.min()}, max {a.max()}) | losowy {b.mean():.1f} (min {b.min()}, max {b.max()})')
