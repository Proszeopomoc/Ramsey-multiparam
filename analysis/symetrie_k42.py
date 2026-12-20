# Grupy automorfizmow i orbity grafow (5,5) na 42 wierzcholkach + porownanie z "pierwszoscia".
import sys, collections
from pynauty import Graph, autgrp
from sympy import Matrix, symbols, factor_list
sys.path.insert(0,'analysis')
from pierwsze_grafy import g6
x=symbols('x')
L=[l for l in open('data/r55_42some.g6') if l.strip()]
rows=[]
for i,l in enumerate(L):
    A=g6(l); n=len(A)
    G=Graph(n, adjacency_dict={v:[u for u in range(n) if A[v][u]] for v in range(n)})
    gens, grpsize1, grpsize2, orbits, norb = autgrp(G)
    size=round(grpsize1*10**grpsize2)
    orb=collections.Counter(collections.Counter(orbits).values())
    fl=factor_list(Matrix(A).charpoly(x).as_expr())[1]
    degs=sorted([f.as_poly(x).degree() for f,e in fl for _ in range(e)],reverse=True)
    rows.append((size,norb,dict(sorted(orb.items())),len(fl)==1 and fl[0][1]==1,degs[:4]))
cnt=collections.Counter((r[0],r[3]) for r in rows)
print("|Aut|  pierwszy  liczba grafow")
for (s,p),c in sorted(cnt.items()): print(f"{s:5}  {str(p):8}  {c}")
print()
print("najbardziej symetryczne:")
for r in sorted(rows,reverse=True)[:8]:
    print(f"  |Aut|={r[0]:3}  orbit {r[1]:2}  rozmiary orbit {r[2]}  pierwszy={r[3]}  czynniki st. {r[4]}")
