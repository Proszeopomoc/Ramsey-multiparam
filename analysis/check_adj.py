# sanity: adjacency laws on random colourings with the general z terms
import itertools, random, networkx as nx
def check(G):
    V=list(G); A={v:set(G[v]) for v in V}; n=len(V); ok=True
    for t in itertools.combinations(V,3):
        a,b,c=t
        red = b in A[a] and c in A[a] and c in A[b]
        blue= not(b in A[a] or c in A[a] or c in A[b])
        if not(red or blue): continue
        for v,u1,u2 in [(a,b,c),(b,a,c),(c,a,b)]:
            if red:
                X1=(A[v]&A[u1])-{v,u1}; X2=(A[v]&A[u2])-{v,u2}; z=len(X1&X2); d=len(A[v])
                ok&= len(X1)+len(X2)-z <= d
            else:
                B=lambda p:{w for w in V if w!=p and w not in A[p]}
                Y1=(B(v)&B(u1))-{v,u1}; Y2=(B(v)&B(u2))-{v,u2}; z=len(Y1&Y2)
                ok&= len(Y1)+len(Y2)-z <= len(B(v))
    return ok
print("adjacency law holds on all random colourings:", all(check(nx.gnp_random_graph(10,random.Random(i).random(),seed=i)) for i in range(40)))
