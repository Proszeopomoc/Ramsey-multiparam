# Kąty: wierzchołki grafu kładziemy na sferze w 3D (trzy najsilniejsze wektory własne macierzy Seidela),
# mierzymy kąty między wierzchołkami i sumy kątów trójkątów sferycznych (nadmiar ponad 180° = pole trójkąta).
import numpy as np, networkx as nx, itertools
D='/home/claude/ramsey-multiparam/data/r55_42some.g6'
L=[l.strip() for l in open(D,'rb') if l.strip()]
def emb(A):
    n=len(A); S=A-(1-A-np.eye(n)); w,v=np.linalg.eigh(S); X=v[:,-3:]; return X/np.linalg.norm(X,axis=1,keepdims=True)
def analiza(A):
    n=len(A); X=emb(A); C=np.clip(X@X.T,-1,1); Th=np.degrees(np.arccos(C))
    iu=np.triu_indices(n,1); red=A[iu]==1
    kr=Th[iu][red].mean(); kb=Th[iu][~red].mean()
    # suma kątów od jednego wierzchołka
    s=[(Th[v][A[v]==1].sum(),Th[v][(A[v]==0)&(np.arange(n)!=v)].sum()) for v in range(n)]
    ex={'czerwone':[],'niebieskie':[],'mieszane':[]}
    for a,b,c in itertools.combinations(range(n),3):
        x,y,z=X[a],X[b],X[c]; e=np.degrees(2*np.arctan2(abs(x@np.cross(y,z)),1+x@y+y@z+z@x))
        k=A[a,b]+A[b,c]+A[a,c]; ex['czerwone' if k==3 else 'niebieskie' if k==0 else 'mieszane'].append(e)
    return kr,kb,np.array(s),{k:np.mean(v) for k,v in ex.items()}
rng=np.random.default_rng(1)
for idx in [1,42,256]:
    G=nx.from_graph6_bytes(L[idx-1]); A=nx.to_numpy_array(G)
    H=G.copy(); nx.double_edge_swap(H,nswap=3000,max_tries=10**6,seed=idx); B=nx.to_numpy_array(H)
    for name,M in (('graf %d'%idx,A),('losowy (te same stopnie)',B)):
        kr,kb,s,ex=analiza(M)
        print(f'{name:26s} śr. kąt do czerwonego {kr:5.1f}°, do niebieskiego {kb:5.1f}° | suma kątów z wierzchołka: czerw {s[:,0].mean():6.0f}±{s[:,0].std():4.0f}, nieb {s[:,1].mean():6.0f}±{s[:,1].std():4.0f} | nadmiar trójkątów: '+', '.join(f'{k} {v:5.1f}°' for k,v in ex.items()))
