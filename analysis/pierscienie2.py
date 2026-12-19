# Metric rings around a centre v (works for asymmetric graphs):
# ring(u) = (colour of uv, number of common neighbours of u and v in that colour).
# For each ring key: average size, average red density inside the ring, and
# average red density towards the next ring.
import itertools, collections, random, networkx as nx, json
def rings(G,v):
    A={u:set(G[u]) for u in G}; n=len(A); R=collections.defaultdict(list)
    for u in G:
        if u==v: continue
        if u in A[v]: R[('R',len(A[u]&A[v]))].append(u)
        else:
            y=sum(1 for z in G if z not in (u,v) and z not in A[u] and z not in A[v])
            R[('B',y)].append(u)
    return R
def stats(Gs):
    acc=collections.defaultdict(lambda:[0,0,0,0])   # count, size, edges, pairs
    for G in Gs:
        for v in G:
            for k,Rk in rings(G,v).items():
                m=len(Rk); e=sum(1 for a,b in itertools.combinations(Rk,2) if G.has_edge(a,b))
                a=acc[k]; a[0]+=1; a[1]+=m; a[2]+=e; a[3]+=m*(m-1)//2
    return {k:(a[1]/a[0], (a[2]/a[3] if a[3] else None), a[0]) for k,a in sorted(acc.items())}
def load(f,k):
    L=open(f).read().split(); random.seed(0)
    return [nx.from_graph6_bytes(s.encode()) for s in random.sample(L,min(k,len(L)))]
out={}
for f,name in [('data/r44_17.g6','(4,4,17)'),('data/r45_24.g6','(4,5,24)'),('data/r55_42some.g6','(5,5,42)')]:
    st=stats(load(f,60)); out[name]={str(k):v for k,v in st.items()}
    print(name)
    for k,(sz,dens,c) in st.items():
        if c>=20: print(f"   ring {k}: avg size {sz:5.2f}  red density inside {('-' if dens is None else f'{dens:.2f}')}  (seen {c}x)")
json.dump(out,open('results/pierscienie.json','w'),indent=1)
