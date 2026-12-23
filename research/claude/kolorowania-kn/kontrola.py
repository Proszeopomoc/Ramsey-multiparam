# Autor: Claude, 23.12.2026. Niezależna kontrola innym algorytmem: kolorowania budowane wierzchołek po wierzchołku
# (lista dobrych kolorowań K_{n-1}, każde rozszerzane na 2^(n-1) sposobów), sprawdzane tylko piątki z nowym wierzchołkiem.
# Liczy s = 5 dla n = 4..7 (pełne listy) oraz wzory zamknięte: s = n -> 2^m - 2; s = n-1 przez włączenia i wyłączenia.
import itertools
def rozszerz(lista, n, s):
    out = []
    for A in lista:                       # A: krotka wierszy-bitmask dla n-1 wierzchołków
        for x in range(1 << (n-1)):       # kolory krawędzi nowego wierzchołka do 0..n-2
            ok = True
            for Q in itertools.combinations(range(n-1), s-1):
                q = sum(1 << v for v in Q)
                for kol in (1, 0):
                    if (x & q) == (q if kol else 0) and all(((A[a] >> b) & 1) == kol for a, b in itertools.combinations(Q, 2)):
                        ok = False; break
                if not ok: break
            if ok:
                B = tuple(A[v] | (((x >> v) & 1) << (n-1)) for v in range(n-1)) + (x,)
                out.append(B)
    return out
s = 5; lista = [(0,)]
for n in range(2, 8):
    lista = rozszerz(lista, n, s)
    print(f"s=5 n={n}: {len(lista)}", flush=True)
from math import comb
def s_eq_n_minus_1(n):   # liczba kolorowań K_n bez jednobarwnej K_{n-1}, włączenia i wyłączenia po zbiorach (n-1)-klik
    m = comb(n, 2); tot = 0
    for j in range(0, n+1):          # j wybranych (n-1)-podzbiorów, wszystkie jednobarwne
        if j == 0: tot += 2**m; continue
        # krawędź uv leży w zbiorze V\{w} gdy w nie należy do {u,v}; j pominiętych wierzchołków J:
        # niepokryte są krawędzie uv z J ⊆ {u,v}: j=1 -> n-1 krawędzi przy w, j=2 -> 1 krawędź, j>=3 -> żadna
        cov = m - {1: n-1, 2: 1}.get(j, 0)
        kolory = 2      # przy j >= 2 dwa zbiory (n-1)-elementowe mają wspólną krawędź (n >= 4), więc jeden kolor
        tot += (-1)**j * comb(n, j) * kolory * 2**(m - cov)
    return tot
for n, s2 in ((5, 4), (6, 5), (7, 6)):
    print(f"wzór: n={n} s={s2}: {s_eq_n_minus_1(n)}")
