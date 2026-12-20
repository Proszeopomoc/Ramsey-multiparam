# Typowanie przypadkow Ramseya: jak symetryczne sa grafy krytyczne w kazdej rodzinie?
import sys, collections, random
from pynauty import Graph, autgrp
from sympy import Matrix, symbols, factor_list
sys.path.insert(0,'analysis')
from pierwsze_grafy import g6
x=symbols('x'); random.seed(0)
fams=[('(3,4)','r34_8'),('(3,5)','r35_13'),('(3,6)','r36_17'),('(3,7)','r37_22'),('(3,9)','r39_35'),
      ('(4,4)','r44_17'),('(4,5)','r45_24'),('(4,6)*','r46_35some'),('(5,5)','r55_42some')]
print(f"{'przypadek':9}{'n':>4}{'grafow':>8}{'|Aut|=1':>9}{'wierzch.-przechodni':>21}{'max|Aut|':>9}{'pierwszych (probka)':>21}")
for nm,f in fams:
    L=[l.strip() for l in open(f'data/{f}.g6') if l.strip()]
    asym=0; vt=0; mx=0; n=None
    for l in L:
        A=g6(l); n=len(A)
        gens,g1,g2,orb,norb=autgrp(Graph(n,adjacency_dict={v:[u for u in range(n) if A[v][u]] for v in range(n)}))
        s=round(g1*10**g2); mx=max(mx,s); asym+=(s==1); vt+=(norb==1)
    S=random.sample(L,min(60,len(L))); pr=0
    for l in S:
        A=g6(l); fl=factor_list(Matrix(A).charpoly(x).as_expr())[1]; pr+=(len(fl)==1 and fl[0][1]==1)
    print(f"{nm:9}{n:>4}{len(L):>8}{asym:>9}{vt:>21}{mx:>9}{f'{pr}/{len(S)}':>21}",flush=True)
