# Autor: Claude, 22.12.2026. Niezależne sprawdzenie świadka (graph6): brak K_s, brak niezależnego K_t, brak indukowanego C5.
# Zwykły brutalny przegląd, bez SAT. Użycie: python3 sprawdz.py s t graph6
import sys, itertools
s, t, g = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
n = ord(g[0]) - 63
bits = "".join(format(ord(c) - 63, "06b") for c in g[1:])
A = [[0]*n for _ in range(n)]; k = 0
for j in range(1, n):
    for i in range(j):
        A[i][j] = A[j][i] = int(bits[k]); k += 1
assert not any(all(A[a][b] for a, b in itertools.combinations(Q, 2)) for Q in itertools.combinations(range(n), s)), "K_s"
assert not any(not any(A[a][b] for a, b in itertools.combinations(Q, 2)) for Q in itertools.combinations(range(n), t)), "niezalezny K_t"
for Q in itertools.combinations(range(n), 5):
    deg = [sum(A[a][b] for b in Q if b != a) for a in Q]
    if deg == [2]*5:                                    # 2-regularny na 5 wierzchołkach = C5
        raise AssertionError(f"indukowany C5 na {Q}")
print(f"OK: graf na {n} wierzchołkach bez K{s}, bez niezależnego K{t}, bez indukowanego C5")
