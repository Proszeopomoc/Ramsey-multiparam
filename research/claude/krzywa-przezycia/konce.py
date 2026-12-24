# Autor: Claude, 24.12.2026. Dokładne liczby oznakowanych kolorowań na końcu rodziny z pełnego katalogu:
# N = suma n!/|Aut(G)| po grafach (czerwone krawędzie); dla s = t dokładamy dopełnienia nieobecne w pliku.
# Uruchamiać z katalogu głównego repo.
import sys, json; sys.path.insert(0, 'analysis')
from pierwsze_grafy import g6
from pynauty import Graph, autgrp, certificate
from math import factorial
def gr(A, n): return Graph(n, adjacency_dict={v: [u for u in range(n) if A[v][u]] for v in range(n)})
def koniec(plik, s, t):
    L = [g6(l.strip()) for l in open(plik) if l.strip()]; n = len(L[0])
    certs = {certificate(gr(A, n)) for A in L}
    N = 0; dop = 0
    for A in L:
        a = round(autgrp(gr(A, n))[1]); N += factorial(n) // a
        if s == t:
            C = [[0 if i == j else 1 - A[i][j] for j in range(n)] for i in range(n)]
            if certificate(gr(C, n)) not in certs: N += factorial(n) // a; dop += 1
    return n, len(L), dop, N
out = {}
for plik, s, t in (('data/r44_16.g6', 4, 4), ('data/r44_17.g6', 4, 4), ('data/r37_22.g6', 3, 7),
                   ('data/r36_17.g6', 3, 6), ('data/r55_42some.g6', 5, 5)):
    n, k, dop, N = koniec(plik, s, t)
    out[f"{s},{t},{n}"] = N
    print(f"({s},{t}) n={n}: grafów w pliku {k}, dołożonych dopełnień {dop}, N = {N:.6e} ({N})")
json.dump({k: str(v) for k, v in out.items()}, open('research/claude/krzywa-przezycia/konce.json', 'w'), indent=1)
