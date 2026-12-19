import numpy as np, networkx as nx
exec(open('szklanka.py').read().split("R=load")[0])
L=open('data/r55_42some.g6').read().split()
idx=np.random.default_rng(11).choice(len(L),100,replace=False)
R=[];ctrl=[]
for i in idx:
    A=nx.to_numpy_array(nx.from_graph6_bytes(L[i].encode()),nodelist=range(42))
    if i%2: A=1-np.eye(42)-A    # polowa jako dopelnienia
    R.append(A); seq=[int(x) for x in A.sum(1)]
    ctrl.append(nx.to_numpy_array(nx.random_degree_sequence_graph(seq,seed=int(i)+9000,tries=500),nodelist=range(42)))
for dim in (3,4,5,6):
    a=np.array([stress(A,dim,starts=8,seed=k) for k,A in enumerate(R)]); b=np.array([stress(A,dim,starts=8,seed=5000+k) for k,A in enumerate(ctrl)])
    ov=np.mean(b>=a.min())
    print(f'{dim}D | Ramsey {a.mean():.5f} ({a.min():.5f}..{a.max():.5f}) | kontrola {b.mean():.5f} ({b.min():.5f}..{b.max():.5f}) | kontroli >= min Ramsey: {ov:.0%} | roznica {100*(a.mean()/b.mean()-1):+.1f}%',flush=True)
