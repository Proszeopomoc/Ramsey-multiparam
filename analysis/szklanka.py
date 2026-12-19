import numpy as np, networkx as nx
from scipy.optimize import minimize
def stress(A,dim,starts=4,seed=0):
    n=len(A); iu=np.triu_indices(n,1); red=A[iu]==1
    rng=np.random.default_rng(seed); best=np.inf
    def fg(z):
        X=z[:-1].reshape(n,dim); b=z[-1]
        D=X[:,None,:]-X[None,:,:]; d=np.sqrt((D**2).sum(-1)+1e-12)
        T=np.where(A==1,1.0,b); np.fill_diagonal(T,0)
        R=(d-T); np.fill_diagonal(R,0)
        f=(R**2).sum()/2
        G=(R/d)[:,:,None]*D; gx=2*G.sum(1)
        gb=-2*((R*(A==0))*(1-np.eye(n))).sum()/2
        return f,np.append(gx.ravel(),gb)
    for s in range(starts):
        z0=np.append(rng.normal(size=n*dim)*0.8,1.2)
        r=minimize(fg,z0,jac=True,method='L-BFGS-B',options={'maxiter':3000})
        best=min(best,r.fun)
    return best/len(iu[0])   # sredni kwadrat bledu na pare
def load(path,k):
    L=open(path).read().split()[:k]
    return [nx.to_numpy_array(nx.from_graph6_bytes(l.encode()),nodelist=range(42)) for l in L]
R=load('data/r55_42some.g6',20)
rng=np.random.default_rng(7)
Rd=[nx.to_numpy_array(nx.gnp_random_graph(42,0.4962,seed=int(rng.integers(1e9)))) for _ in range(20)]
print('dim | Ramsey R(5,5) naprezenie sr (min..max) | losowe sr (min..max)')
for dim in (2,3,5,10,20):
    a=np.array([stress(A,dim,seed=i) for i,A in enumerate(R)]); b=np.array([stress(A,dim,seed=100+i) for i,A in enumerate(Rd)])
    print(f'{dim:3d} | {a.mean():.5f} ({a.min():.5f}..{a.max():.5f}) | {b.mean():.5f} ({b.min():.5f}..{b.max():.5f})',flush=True)
