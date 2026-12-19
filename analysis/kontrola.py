import numpy as np, networkx as nx
exec(open('szklanka.py').read().split("R=load")[0])
R=load('data/r55_42some.g6',20)
ctrl=[]
for i,A in enumerate(R):
    seq=[int(x) for x in A.sum(1)]
    G=nx.random_degree_sequence_graph(seq,seed=500+i,tries=200); ctrl.append(nx.to_numpy_array(G,nodelist=range(42)))
print('kontrola: rozrzut stopni',sorted({int(c.sum(1).max()-c.sum(1).min()) for c in ctrl}),' max klika',max(max(len(q) for q in nx.find_cliques(nx.from_numpy_array(c))) for c in ctrl))
print('dim | Ramsey | losowe z tymi samymi stopniami')
for dim in (2,3,5,7,10,15):
    a=np.array([stress(A,dim,seed=i) for i,A in enumerate(R)]); b=np.array([stress(A,dim,seed=300+i) for i,A in enumerate(ctrl)])
    sep='ROZDZIELA' if (a.min()>b.max() or a.max()<b.min()) else 'naklada sie'
    print(f'{dim:3d} | {a.mean():.5f} ({a.min():.5f}..{a.max():.5f}) | {b.mean():.5f} ({b.min():.5f}..{b.max():.5f}) {sep}',flush=True)
