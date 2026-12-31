# Claude, 31.12.2026: kontrola dla klauzul świadków (-w) w sklejanie24.py. Klauzule świadków są prawdziwe tylko wtedy,
# gdy wszystkie niebieskie krawędzie przy v są twarde, więc kontrola bierze ze znanego (5,5,42) (w obu kolorach) wierzchołek
# stopnia d, którego KAŻDA niebieska krawędź vx jest twarda: wspólne czerwone sąsiedztwo v i x zawiera czerwony trójkąt.
# Wypisuje g6 czerwonego sąsiedztwa takiego wierzchołka (na stderr: numer grafu, kolor, wierzchołek).
import sys, itertools
from kontrola_sasiedztwa import g6, do_g6
def twarde(M, n, v):
    for x in range(n):
        if x == v or M[v][x]: continue
        C = [u for u in range(n) if u not in (v, x) and M[v][u] and M[x][u]]
        if not any(M[a][b] and M[a][c] and M[b][c] for a, b, c in itertools.combinations(C, 3)): return False
    return True
d = int(sys.argv[2])
for nr, line in enumerate(open(sys.argv[1]), 1):
    n, M0 = g6(line)
    for kol in (1, 0):
        M = M0 if kol else [[(1 - M0[i][j]) if i != j else 0 for j in range(n)] for i in range(n)]
        for v in range(n):
            if sum(M[v]) == d and twarde(M, n, v):
                R = [u for u in range(n) if M[v][u]]
                print(do_g6(d, [[M[a][b] for b in R] for a in R]))
                print(f"graf {nr} kolor {'czerwony' if kol else 'dopelnienie'} wierzcholek {v}", file=sys.stderr)
                raise SystemExit
raise SystemExit("brak wierzcholka ze wszystkimi niebieskimi twardymi")
