# Wszystkie grafy (3,5) metodą „dokładaj wierzchołek”: nowy wierzchołek łączy się ze zbiorem niezależnym (brak trójkąta),
# a reszta nie może mieć niezależnej czwórki (z nowym byłaby piątka). Izomorfizmy odsiewa pynauty.
import itertools, networkx as nx, pynauty
def cert(G): return pynauty.certificate(pynauty.Graph(G.number_of_nodes(),adjacency_dict={v:list(G[v]) for v in G}))
def indep4(G,S):
    S=list(S)
    for q in itertools.combinations(S,4):
        if not any(G.has_edge(a,b) for a,b in itertools.combinations(q,2)): return True
    return False
lvl={cert(nx.empty_graph(1)):nx.empty_graph(1)}
print(1,1,0,0)
for n in range(2,15):
    nxt={}
    for G in lvl.values():
        m=G.number_of_nodes()
        for r in range(0,m+1):
            for N in itertools.combinations(range(m),r):
                if any(G.has_edge(a,b) for a,b in itertools.combinations(N,2)): continue
                if indep4(G,set(range(m))-set(N)): continue
                H=G.copy(); H.add_node(m); H.add_edges_from((m,x) for x in N); c=cert(H)
                if c not in nxt: nxt[c]=H
    lvl=nxt
    if not lvl: print(n,0); break
    es=[H.number_of_edges() for H in lvl.values()]
    if n>=7:
        import numpy as np
        def rS(A):
            m=len(A); M=A-(1-A-np.eye(m)); w=np.sort(np.linalg.eigvalsh(M)); s=np.diff(w); a,b=s[:-1],s[1:]; mx=np.maximum(a,b); ok=mx>1e-9
            return np.mean(np.minimum(a,b)[ok]/mx[ok])
        rv=[rS(nx.to_numpy_array(H,nodelist=sorted(H))) for H in lvl.values()]
        rng=np.random.default_rng(n); rr=[]
        for H in list(lvl.values())[:300]:
            K=H.copy()
            try: nx.double_edge_swap(K,nswap=20*n,max_tries=10**5,seed=int(rng.integers(1e9)))
            except Exception: pass
            rr.append(rS(nx.to_numpy_array(K,nodelist=sorted(K))))
        print("   r: grafy (3,5,%d) %.3f | losowe o tych samych stopniach %.3f" % (n,np.mean(rv),np.mean(rr)),flush=True)
    print(n,len(lvl),min(es),max(es),flush=True)
