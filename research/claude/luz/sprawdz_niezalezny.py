# Claude, 29.12.2026: NIEZALEŻNE sprawdzenie (inny język, inny algorytm niż luz.c) kontrprzykładu „zerowy luz nie blokuje
# rozszerzenia”: dla każdego grafu z pliku liczymy L1 metodą siłową (przełóż krawędź, szukaj jednobarwnej K_s / K_t
# wśród wszystkich podzbiorów zawierających tę krawędź), oraz czy graf rozszerza się o wierzchołek (pełne przejrzenie
# 2^n kolorowań nowych krawędzi dla małych n, z odcinaniem).
import sys, itertools
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = [[0] * n for _ in range(n)]; k = 0
    for j in range(1, n):
        for i in range(j):
            A[i][j] = A[j][i] = bits[k]; k += 1
    return A
def mono_przez(A, u, v, s, t):     # czy istnieje jednobarwna K_s (kolor 1) / K_t (kolor 0) zawierająca u i v
    n = len(A); c = A[u][v]; k = s if c else t
    W = [w for w in range(n) if w not in (u, v) and A[u][w] == c and A[v][w] == c]
    for Q in itertools.combinations(W, k - 2):
        if all(A[x][y] == c for x, y in itertools.combinations(Q, 2)): return True
    return False
def L1(A, s, t):
    n = len(A); c = 0
    for u, v in itertools.combinations(range(n), 2):
        A[u][v] ^= 1; A[v][u] ^= 1; c += not mono_przez(A, u, v, s, t); A[u][v] ^= 1; A[v][u] ^= 1
    return c
def rozszerza(A, s, t):            # przeszukiwanie z nawrotami kolorów krawędzi do nowego wierzchołka
    n = len(A); kol = [None] * n
    def zle(m):                    # czy kolory kol[0..m] tworzą z nowym wierzchołkiem jednobarwną klikę
        for c, k in ((1, s), (0, t)):
            S = [w for w in range(m + 1) if kol[w] == c]
            if m not in S: continue
            for Q in itertools.combinations([w for w in S if w != m], k - 2):
                if all(A[m][q] == c for q in Q) and all(A[x][y] == c for x, y in itertools.combinations(Q, 2)): return True
        return False
    def rek(m):
        if m == n: return True
        for c in (0, 1):
            kol[m] = c
            if not zle(m) and rek(m + 1): return True
        kol[m] = None; return False
    return rek(0)
s, t, plik, lim = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]); roz = len(sys.argv) > 5
for i, l in enumerate(x.strip() for x in open(plik) if x.strip()):
    if i >= lim: break
    A = g6(l); print(f"({s},{t}) n={len(A)} graf {i}: L1 = {L1(A, s, t)}" + (f", rozszerza się o wierzchołek: {rozszerza(A, s, t)}" if roz else ""), flush=True)
