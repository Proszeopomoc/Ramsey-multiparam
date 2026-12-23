# Autor: Claude, 23.12.2026. Liczba oznakowanych 2-kolorowań K42 bez jednobarwnej K5, ZAKŁADAJĄC pełność katalogu
# McKaya–Radziszowskiego (data/r55_42some.g6: 328 grafów, po jednym z pary graf–dopełnienie). Wzór: suma 42!/|Aut(G)|.
# Uruchamiać z katalogu głównego repo.
import sys; sys.path.insert(0, 'analysis')
from pierwsze_grafy import g6
from pynauty import Graph, autgrp, certificate
from math import factorial
from collections import Counter
from sympy import factorint
n = 42
L = [l.strip() for l in open('data/r55_42some.g6') if l.strip()]
G = lambda A: Graph(n, adjacency_dict={v: [u for u in range(n) if A[v][u]] for v in range(n)})
certs = {certificate(G(g6(l))) for l in L}
auts, comp = [], 0
for l in L:
    A = g6(l); C = [[0 if i == j else 1-A[i][j] for j in range(n)] for i in range(n)]
    comp += certificate(G(C)) in certs; auts.append(round(autgrp(G(A))[1]))
assert len(certs) == len(L) == 328 and comp == 0          # 328 różnych grafów, żadne dopełnienie w pliku: razem 656
S = 2 * sum(factorial(n) // a for a in auts)
print("|Aut|:", dict(Counter(auts)))
print("liczba:", S, "=", S // factorial(n), "* 42!")
print("czynniki:", factorint(S))
