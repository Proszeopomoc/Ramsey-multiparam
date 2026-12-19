# Candidate law: two red neighbours u1,u2 of v, each sharing >=12 common red
# neighbours with v, are never joined by a red edge. Check on all (5,5,42) graphs
# and record the degree of v when such pairs exist.
import itertools, networkx as nx, collections
viol=0; pairs=0; degs=collections.Counter(); thr=collections.Counter()
for s in open('data/r55_42some.g6').read().split():
    G=nx.from_graph6_bytes(s.encode()); A={u:set(G[u]) for u in G}
    for v in G:
        hi=[u for u in A[v] if len(A[u]&A[v])>=12]
        for a,b in itertools.combinations(hi,2):
            pairs+=1; degs[len(A[v])]+=1
            if b in A[a]: viol+=1
        # strongest threshold t such that x>=t neighbours are pairwise non-adjacent
        for t in range(14,5,-1):
            S=[u for u in A[v] if len(A[u]&A[v])>=t]
            if any(b in A[a] for a,b in itertools.combinations(S,2)):
                thr[t+1]+=1; break
print("pairs checked:",pairs," red edges among them:",viol," degrees of centre:",dict(degs))
print("smallest threshold t with 'x>=t ring is red-independent', per (graph,vertex):",dict(sorted(thr.items())))
