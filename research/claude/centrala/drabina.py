# Drabina planów: bierzemy gotowy plan (graf bez K5 na m punktach) i dokładamy k nowych abonentów.
# Ile rozmów (krawędzi do nowych i między nowymi) MUSI zostać niepołączonych, żeby nigdzie nie było jednokolorowej K5? (MaxSAT dokładnie)
import sys, itertools, networkx as nx, time
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF
def mono_cliques(G,size):
    if size==0: return [()]
    return [tuple(q) for q in nx.enumerate_all_cliques(G) if len(q)==size] if size>1 else [(v,) for v in G]
def deficit(G,k,limit=None):
    m=G.number_of_nodes(); H=nx.complement(G); new=list(range(m,m+k))
    vid={};c=0
    def var(e,col):
        nonlocal c
        if (e,col) not in vid: c+=1;vid[(e,col)]=c
        return vid[(e,col)]
    E=[(o,x) for x in new for o in range(m)]+list(itertools.combinations(new,2))
    w=WCNF()
    for e in E: w.append([-var(e,0),-var(e,1)]); 
    cl={0:{},1:{}}
    for col,GG in ((0,G),(1,H)):
        for s in range(0,5): cl[col][s]=mono_cliques(GG,s) if s>0 else [()]
    for j in range(1,min(k,5)+1):
        for X in itertools.combinations(new,j):
            for col in (0,1):
                for Q in cl[col][5-j]:
                    lits=[]
                    for x in X:
                        for o in Q: lits.append(-var((o,x),col))
                    for a,b in itertools.combinations(X,2): lits.append(-var((a,b),col))
                    w.append(lits)
    for e in E: w.append([var(e,0),var(e,1)],weight=1)
    with RC2(w) as rc: rc.compute(); return rc.cost,len(E)
mode=sys.argv[1]
if mode=='cyrk':
    S={1,5,8,12,13,14,17,18,19,20}; n=41
    G=nx.Graph(); G.add_nodes_from(range(n))
    for i in range(n):
        for j in range(i+1,n):
            if min(j-i,n-j+i) in S: G.add_edge(i,j)
    base=[('cyrkulant 41',G)]
else:
    L=[l.strip() for l in open('/home/claude/ramsey-multiparam/data/r55_42some.g6','rb') if l.strip()]
    base=[('graf %d'%i,nx.from_graph6_bytes(L[i-1])) for i in map(int,sys.argv[2].split(','))]
for name,G in base:
    for k in range(1,int(sys.argv[3])+1):
        t=time.time(); d,E=deficit(G,k)
        print(f'{name}: +{k} abonentów → n={G.number_of_nodes()+k}: niepołączonych musi zostać {d} z {E} nowych rozmów ({time.time()-t:.0f}s)',flush=True)
