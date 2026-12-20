# Ground truth: exhaustive scan over ALL symmetric difference sets.
# For each n classify:
#   ok      - a square colouring (2nd eigenvalue multiplicity >= 3) with no mono K5 exists
#   cause 1 - no square colouring exists at all (arithmetic obstruction)
#   cause 2 - square colourings exist but every one has a monochromatic K5
import numpy as np, networkx as nx, sys
def circ(n,S): return nx.Graph([(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%n in S or (i-j)%n in S])
def cl(G): return max((len(c) for c in nx.find_cliques(G)),default=1)
def mult2(G):
    ev=np.sort(np.linalg.eigvalsh(nx.to_numpy_array(G)))[::-1]
    return int(sum(abs(ev[1:]-ev[1])<1e-7))
def fac(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def isp(n): return n>1 and len(fac(n))==1 and list(fac(n).values())[0]==1
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for n in range(lo,hi+1):
    H=n//2; sq_any=False; sq_ok=False
    for m in range(1,1<<H):
        S=set()
        for k in range(H):
            if m>>k&1: S|={k+1,n-k-1}
        G=circ(n,S)
        e=G.number_of_edges()
        if e==0 or e==n*(n-1)//2: continue
        if mult2(G)<3: continue
        sq_any=True
        if cl(G)<5 and cl(nx.complement(G))<5: sq_ok=True; break
    res="ok      " if sq_ok else ("CAUSE 2 " if sq_any else "CAUSE 1 ")
    sp=isp(n) and isp((n-1)//2)
    f="*".join(f"{p}^{e}" if e>1 else str(p) for p,e in fac(n).items())
    print(f" {n:2d} | {res} | safe prime: {str(sp):5s} | {f}",flush=True)
