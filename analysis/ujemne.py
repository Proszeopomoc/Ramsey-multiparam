import numpy as np, networkx as nx, os, json
from scipy.stats import wasserstein_distance as W
D='data'
F=[('R(3,4)','r34_8.g6',8),('R(3,5)','r35_13.g6',13),('R(4,4)','r44_17.g6',17),('R(3,6)','r36_17.g6',17),('R(3,7)','r37_22.g6',22),('R(4,5)','r45_24.g6',24),('R(3,9)','r39_35.g6',35),('R(4,6)*','r46_35some.g6',35),('R(5,5)*','r55_42some.g6',42)]
rng=np.random.default_rng(1); out={}
def negs(A): w=np.linalg.eigvalsh(A); return np.sort(w[w<-1e-9])/np.sqrt(len(A))
print(f'{"rodzina":8s} {"n":>3s} | {"ile ujemnych R/los":>18s} | {"srednia R/los":>15s} | {"rozrzut R/los":>15s} | odleglosc rozkladu R-los vs los-los')
for name,fn,n in F:
    L=open(os.path.join(D,fn)).read().split()
    if len(L)>200: L=[L[i] for i in rng.choice(len(L),200,replace=False)]
    G=[nx.to_numpy_array(nx.from_graph6_bytes(l.encode()),nodelist=range(n)) for l in L]
    if name.startswith('R(5,5)'): G=G+[1-np.eye(n)-A for A in G]
    C=[]
    for k in range(200):
        A=G[k%len(G)]
        try: C.append(nx.to_numpy_array(nx.random_degree_sequence_graph([int(x) for x in A.sum(1)],seed=k,tries=300),nodelist=range(n)))
        except Exception: pass
    for col in ('czerw','nieb'):
        GG=G if col=='czerw' else [1-np.eye(n)-A for A in G]; CC=C if col=='czerw' else [1-np.eye(n)-A for A in C]
        rn=[negs(A) for A in GG]; cn=[negs(A) for A in CC]
        R=np.concatenate(rn); Cc=np.concatenate(cn); half=len(cn)//2
        C1=np.concatenate(cn[:half]); C2=np.concatenate(cn[half:])
        dRC=W(R,Cc); dCC=W(C1,C2)
        out[f'{name} {col}']=dict(n=n,cnt=(np.mean([len(x) for x in rn]),np.mean([len(x) for x in cn])),mean=(R.mean(),Cc.mean()),std=(R.std(),Cc.std()),dRC=dRC,dCC=dCC)
        print(f'{name+" "+col:14s} {n:3d} | {np.mean([len(x) for x in rn]):6.1f} / {np.mean([len(x) for x in cn]):6.1f} | {R.mean():+.3f} / {Cc.mean():+.3f} | {R.std():.3f} / {Cc.std():.3f} | {dRC:.4f} vs {dCC:.4f}  x{dRC/max(dCC,1e-9):.1f}',flush=True)
json.dump(out,open('ujemne.json','w'),indent=1)
