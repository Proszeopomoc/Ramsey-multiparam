import numpy as np, networkx as nx, sys
rng=np.random.default_rng(5)
def rS(A):
    n=len(A); M=A-(1-A-np.eye(n)); w=np.sort(np.linalg.eigvalsh(M)); s=np.diff(w); a,b=s[:-1],s[1:]; m=np.maximum(a,b); ok=m>1e-9
    return np.mean(np.minimum(a,b)[ok]/m[ok])
def load(f): return [nx.from_graph6_bytes(l.strip()) for l in open(f,'rb') if l.strip()]
def stat(name,Gs):
    v=np.array([rS(nx.to_numpy_array(G,nodelist=sorted(G))) for G in Gs]); print(f'{name:48s} grafów {len(v):4d}  <r> = {v.mean():.3f} ± {v.std()/np.sqrt(len(v)):.3f}',flush=True); return v
def degmatch(Gs,k=1):
    out=[]
    for i,G in enumerate(Gs):
        for j in range(k):
            H=G.copy(); nx.double_edge_swap(H,nswap=40*H.number_of_nodes(),max_tries=10**7,seed=i*7+j); out.append(H)
    return out
D='/home/claude/ramsey-multiparam/data/'
E=load(D+'r55_42some.g6'); stat('(5,5,42) znane',E); stat('losowe o tych samych stopniach co (5,5,42)',degmatch(E))
stat('losowe 21-regularne na 42',[nx.random_regular_graph(21,42,seed=s) for s in range(300)])
S7=load(D+'r37_22.g6'); stat('(3,7,22) znane',S7); stat('losowe o tych samych stopniach co (3,7,22)',degmatch(S7))
for n in (30,36):
    G=load(f'/tmp/law/r{n}.g6'); stat(f'(5,5,{n}) znalezione wyżarzaniem (nie ekstremalne)',G); stat(f'  te same stopnie, losowo',degmatch(G,5))
