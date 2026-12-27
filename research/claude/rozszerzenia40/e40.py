# Krok 40+2: z grafu (5,5,42) usuwamy 2 wierzchołki; do 40-punktowego kawałka dokładamy 2 nowych abonentów
# na wszystkie sposoby (wyliczanie wszystkich rozwiązań SAT z blokowaniem) i sprawdzamy, czy każdy wynik jest w katalogu.
import itertools, time, sys, networkx as nx, pynauty
from pysat.solvers import Solver
L=[l.strip() for l in open('data/r55_42some.g6','rb') if l.strip()]
def cert(G):
    g=pynauty.Graph(G.number_of_nodes(),adjacency_dict={v:list(G[v]) for v in G}); return pynauty.certificate(g)
KAT=set()
for s in L:
    G=nx.from_graph6_bytes(s); KAT.add(cert(G)); KAT.add(cert(nx.complement(G)))
def rozszerz(K,k=2):
    m=K.number_of_nodes(); H=nx.complement(K); new=list(range(m,m+k))
    E=[(o,x) for x in new for o in range(m)]+list(itertools.combinations(new,2)); V={e:i+1 for i,e in enumerate(E)}
    cl=[]
    def cliq(GG,s): return [()] if s==0 else ([(v,) for v in GG] if s==1 else [tuple(q) for q in nx.enumerate_all_cliques(GG) if len(q)==s])
    for j in range(1,k+1):
        for X in itertools.combinations(new,j):
            for col,GG in ((1,K),(0,H)):
                for Q in cliq(GG,5-j):
                    lits=[]
                    for x in X:
                        for o in Q: lits.append(-V[(o,x)] if col else V[(o,x)])
                    for a,b in itertools.combinations(X,2): lits.append(-V[(a,b)] if col else V[(a,b)])
                    cl.append(lits)
    s=Solver(name='cadical195',bootstrap_with=cl); sols=0; nowe=0
    while s.solve():
        mdl=s.get_model(); F=K.copy(); F.add_nodes_from(new)
        for e,v in V.items():
            if mdl[v-1]>0: F.add_edge(*e)
        sols+=1
        if cert(F) not in KAT: nowe+=1
        s.add_clause([-v if mdl[v-1]>0 else v for v in V.values()])
    return sols,nowe
shard,ns=int(sys.argv[1]),int(sys.argv[2]); t=time.time(); tot=0; new=0; cnt=0
for gi in range(shard,len(L),ns):
    G=nx.from_graph6_bytes(L[gi])
    gs=0; gn=0
    for a,b in itertools.combinations(range(42),2):
        K=nx.convert_node_labels_to_integers(G.subgraph([v for v in range(42) if v not in (a,b)]))
        s_,n_=rozszerz(K); tot+=s_; new+=n_; cnt+=1; gs+=s_; gn+=n_
        if n_: print("NOWY GRAF? graf",gi+1,"usunięte",a,b,flush=True)
    print(f"graf {gi+1}: kawałków 861, rozszerzeń {gs}, poza katalogiem {gn}",flush=True)
print(f"SHARD {shard}/{ns} RAZEM: kawałków {cnt}, rozszerzeń {tot}, poza katalogiem {new}, czas {time.time()-t:.0f}s")
#print(f"kawałków 40-punktowych: {cnt}, rozszerzeń łącznie: {tot}, poza katalogiem: {new}, czas {time.time()-t:.0f}s ({(time.time()-t)/cnt:.2f}s na kawałek)')
