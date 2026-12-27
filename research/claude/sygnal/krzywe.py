import numpy as np, networkx as nx, glob
rng=np.random.default_rng(1)
def rS(A):
    m=len(A); M=A-(1-A-np.eye(m)); w=np.sort(np.linalg.eigvalsh(M)); s=np.diff(w); a,b=s[:-1],s[1:]; mx=np.maximum(a,b); ok=mx>1e-9
    return np.mean(np.minimum(a,b)[ok]/mx[ok])
def ctrl(G):
    K=G.copy()
    try: nx.double_edge_swap(K,nswap=30*K.number_of_nodes(),max_tries=10**6,seed=int(rng.integers(1e9)))
    except Exception: pass
    return rS(nx.to_numpy_array(K,nodelist=sorted(K)))
Rv={'35':14,'36':18,'44':18}
out=[]
for fam in ('35','36','44'):
    print('rodzina',fam)
    for n in range(8,18):
        f=f'/tmp/kr/s{fam}_{n}.txt'
        try: L=[l.split()[1].encode() for l in open(f) if l.split()[0]=='0']
        except FileNotFoundError: continue
        if len(L)<5: continue
        G=[nx.from_graph6_bytes(x) for x in L]
        a=np.mean([rS(nx.to_numpy_array(g,nodelist=sorted(g))) for g in G]); b=np.mean([ctrl(g) for g in G for _ in range(3)])
        x=n/(Rv[fam]-1); out.append((fam,n,x,a,b)); print(f'  n={n} (n/(R−1)={x:.2f}): wyżarzanie {a:.3f}, losowe te same stopnie {b:.3f}, różnica {b-a:+.3f}',flush=True)
import json; json.dump(out,open('/tmp/kr/krzywe.json','w'))
