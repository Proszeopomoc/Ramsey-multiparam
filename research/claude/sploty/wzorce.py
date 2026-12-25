# Które 2-kolorowania małego K_m WYMUSZAJĄ (w każdym ułożeniu) splot dwóch rozłącznych trójkątów w tym samym kolorze?
# Λ = Σ lk mod 2 po parach rozłącznych trójkątów jednokolorowych w tym samym kolorze (RR albo BB).
# Λ jest niezmiennikiem, gdy dla każdej pary rozłącznych krawędzi e,f liczba par (T1∋e, T2∋f) typu RR/BB jest parzysta.
import itertools, sys, collections
sys.path.insert(0,'/tmp/tl'); from tl import lk2
m=int(sys.argv[1])
E=list(itertools.combinations(range(m),2)); eid={e:i for i,e in enumerate(E)}
T=list(itertools.combinations(range(m),3))
TE=[[eid[x] for x in itertools.combinations(t,2)] for t in T]
PP=[(i,j) for i,j in itertools.combinations(range(len(T)),2) if not set(T[i])&set(T[j])]
P=[(t,t*t,t*t*t) for t in range(1,m+1)]
LK=[lk2(P,T[i],T[j]) for i,j in PP]
# dla każdej pary trójkątów: lista par rozłącznych krawędzi (e∈T1, f∈T2)
EF=[[ (a,b) for a in TE[i] for b in TE[j]] for i,j in PP]
def kanon(col):
    best=None
    for p in itertools.permutations(range(m)):
        s=tuple(col[eid[tuple(sorted((p[a],p[b])))]] for a,b in E)
        if best is None or s<best: best=s
    return best
wym=set(); ile_niezm=0
for mask in range(1<<len(E)):
    col=[(mask>>k)&1 for k in range(len(E))]
    mono=[ (col[a]==col[b]==col[c]) and col[a] or (-1 if not(col[a]==col[b]==col[c]) else 0) for a,b,c in TE]
    # mono: 1 = czerwony, 0 = niebieski, -1 = mieszany
    N=collections.Counter(); lam=0
    for k,(i,j) in enumerate(PP):
        if mono[i]>=0 and mono[i]==mono[j]:
            lam^=LK[k]
            for a,b in EF[k]: N[(min(a,b),max(a,b))]+=1
    if any(v%2 for v in N.values()): continue
    ile_niezm+=1
    if lam: wym.add(mask)
print(f'm={m}: kolorowań {1<<len(E)}, z niezmiennikiem {ile_niezm}, wymuszających {len(wym)}')
if m<=7 and len(wym)<2000:
    kl=set(kanon([(x>>k)&1 for k in range(len(E))]) for x in wym)
    for k in kl: print('  klasa: czerwonych krawędzi',sum(k))
def zawiera(n,edges,H):
    import networkx as nx
    from networkx.algorithms import isomorphism as iso
    G=nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(edges)
    return iso.GraphMatcher(G,H).subgraph_is_monomorphic()
import networkx as nx
K6=nx.complete_graph(6); K7mK3=nx.complete_multipartite_graph(3,1,1,1,1)
kl=set(kanon([(x>>k)&1 for k in range(len(E))]) for x in wym)
nowe=0
for k in kl:
    red=[E[i] for i in range(len(E)) if k[i]]; blue=[E[i] for i in range(len(E)) if not k[i]]
    ok=any(zawiera(m,g,H) for g in (red,blue) for H in (K6,K7mK3))
    if not ok:
        nowe+=1; print('NOWY wzorzec mieszany: czerwone',red)
print('klas',len(kl),'nowych (bez jednokolorowego K6 i K7-K3):',nowe)
