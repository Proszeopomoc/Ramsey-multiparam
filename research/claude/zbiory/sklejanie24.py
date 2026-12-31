# Claude, 31.12.2026: pilot — czy dobre K42 może mieć wierzchołek v czerwonego stopnia d (tu d = 24, `BrakStopnia42 24`)?
# Czerwone sąsiedztwo v to ustalony graf G (4,5,d) na wierzchołkach 0..d-1, v = d, niebieskie sąsiedztwo B = d+1..41.
# Zmienne: krawędzie w B i między B a G (prawda = czerwona). Klauzule: brak czerwonej i niebieskiej K5 w całym K42.
# Wynik UNSAT dla każdego G z pełnego katalogu (4,5,24) dowodzi `BrakStopnia42 24` (z certyfikatami LRAT — następny krok).
# Kontrola poprawności: dla wierzchołka znanego grafu (5,5,42) o stopniu d i jego sąsiedztwa musi wyjść SAT.
# Użycie: python sklejanie24.py G.g6 > f.cnf      (n = 42; d = liczba wierzchołków G)
import sys, itertools

def g6(line):
    b = [ord(c) - 63 for c in line.strip()]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    M = [[0] * n for _ in range(n)]; k = 0
    for j in range(1, n):
        for i in range(j):
            M[i][j] = M[j][i] = bits[k]; k += 1
    return n, M

d, MG = g6(open(sys.argv[1]).readline())
N = 42; v = d
var = {}; nv = 0
stale = {}
for i in range(N):
    for j in range(i + 1, N):
        if j < d: stale[(i, j)] = MG[i][j]
        elif i < d and j == v: stale[(i, j)] = 1
        elif i == v: stale[(i, j)] = 0
        else:
            nv += 1; var[(i, j)] = nv
kl = []
for S in itertools.combinations(range(N), 5):
    E = list(itertools.combinations(S, 2))
    for kol in (1, 0):
        if any(e in stale and stale[e] != kol for e in E): continue
        zm = [var[e] for e in E if e in var]
        if not zm: raise SystemExit("jednobarwna K5 w części ustalonej — błąd danych")
        kl.append([-x if kol else x for x in zm])
print(f"p cnf {nv} {len(kl)}")
for c in kl: print(" ".join(map(str, c)) + " 0")
