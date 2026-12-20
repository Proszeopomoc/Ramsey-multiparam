# Laczenie starego repo (Delta = min liczba K5 przy dolozeniu wierzcholka 42->43) z symetria grafow K42.
# Delta(G) = min_x [ #czerwonych K4 calkiem w N + #niebieskich K4 calkiem poza N ]  -> MaxSAT (RC2), dokladnie.
import sys, time, collections
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from pynauty import Graph, autgrp
from sympy import Matrix, symbols, factor_list
sys.path.insert(0,'analysis')
from pierwsze_grafy import g6
from dolozenie_wierzcholka import cliques
x=symbols('x')
L=[l.strip() for l in open('data/r55_42some.g6') if l.strip()]
lo,hi=int(sys.argv[1]),int(sys.argv[2])
out=open(f'results/delta_sym_{lo}_{hi}.tsv','w')
for k in range(lo,min(hi,len(L))):
    A=g6(L[k]); n=42; t=time.time()
    R=cliques(n,lambda i,j:A[i][j]==1,4); B=cliques(n,lambda i,j:i!=j and A[i][j]==0,4)
    w=WCNF()
    for q in R: w.append([-(v+1) for v in q],weight=1)
    for q in B: w.append([(v+1) for v in q],weight=1)
    rc=RC2(w); m=rc.compute(); d=rc.cost
    N=set(v-1 for v in m if 0<v<=n)
    G=Graph(n, adjacency_dict={v:[u for u in range(n) if A[v][u]] for v in range(n)})
    gens,_,_,orb,_=autgrp(G); aut=2 if gens else 1
    # czy optymalne sasiedztwo szanuje lustro? (x_s(v)=x_v lub x_s(v)=1-x_v)
    rel='-'
    if gens:
        s=gens[0]; same=sum((v in N)==(s[v] in N) for v in range(n))
        rel=f"zgodne {same}/42"
    print(f"{k}\t{aut}\t{d}\t{len(N)}\t{rel}\t{time.time()-t:.1f}s",file=out,flush=True)
