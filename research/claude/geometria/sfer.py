# Sferyczność (pilot): najmniejszy wymiar d, w którym graf da się wpisać w punkty: krawędź <=> odległość < 1.
import numpy as np, sys, random
def g6(s):
    s=s.strip(); n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63; bits+= [(v>>k)&1 for k in range(5,-1,-1)]
    A=np.zeros((n,n),int); k=0
    for j in range(1,n):
        for i in range(j):
            A[i,j]=A[j,i]=bits[k]; k+=1
    return A
def fits(A,d,seed,it=3000,m=0.02):
    n=len(A); S=np.where(A==1,1.0,-1.0); np.fill_diagonal(S,0)
    rng=np.random.default_rng(seed); X=rng.normal(size=(n,d))*0.5
    mo=np.zeros_like(X); v=np.zeros_like(X); lr=0.02
    for t in range(1,it+1):
        D=((X[:,None,:]-X[None,:,:])**2).sum(-1)
        r=np.maximum(0,m-S*(1-D)); 
        if t%100==0 and not r.any(): return True
        G=2*r*S   # dL/dD
        np.fill_diagonal(G,0)
        g=2*(G.sum(1)[:,None]*X - G@X)
        mo=0.9*mo+0.1*g; v=0.999*v+0.001*g*g
        X-=lr*(mo/(1-0.9**t))/(np.sqrt(v/(1-0.999**t))+1e-8)
    D=((X[:,None,:]-X[None,:,:])**2).sum(-1)
    return not np.maximum(0,-S*(1-D)).any()
def mindim(A,ds,restarts=2):
    for d in ds:
        if any(fits(A,d,s) for s in range(restarts)): return d
    return 99
if __name__=='__main__':
    which,k=sys.argv[1],int(sys.argv[2]); ds=list(range(2,26))
    random.seed(1)
    if which=='ext':
        L=[l for l in open(sys.argv[3]) if l.strip()]; Gs=[g6(l) for l in random.sample(L,k)]
    else:
        n,p=int(sys.argv[3]),float(sys.argv[4]); Gs=[]
        rng=np.random.default_rng(7)
        for _ in range(k):
            U=np.triu((rng.random((n,n))<p).astype(int),1); Gs.append(U+U.T)
    for A in Gs:
        print(len(A), round(A.sum()/(len(A)*(len(A)-1)),3), mindim(A,ds), flush=True)
