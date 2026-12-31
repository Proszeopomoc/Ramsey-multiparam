# Claude, 31.12.2026: dla każdego wierzchołka (5,5,42) (328 grafów, oba kolory = 656 grafów) wypisuje g6 niebieskiego sąsiedztwa B
# z kolorem czerwonym = krawędź; opis wierzchołka ("S stopien graf kolor v") idzie na stderr w tej samej kolejności. Dla tau_k4.c (β(B) = największy podzbiór bez czerwonej K4).
import sys
sys.path.insert(0, 'research/claude/zbiory')
from kontrola_sasiedztwa import g6, do_g6
i, N = int(sys.argv[1]), int(sys.argv[2]); k = 0
for nr, line in enumerate(open('data/r55_42some.g6'), 1):
    n, M0 = g6(line)
    for kol in (1, 0):
        M = M0 if kol else [[(1 - M0[a][b]) if a != b else 0 for b in range(n)] for a in range(n)]
        for v in range(n):
            k += 1
            if k % N != i: continue
            B = [u for u in range(n) if u != v and not M[v][u]]
            print(f"S {sum(M[v])} {nr} {kol} {v}", file=sys.stderr)
            print(do_g6(len(B), [[M[a][b] for b in B] for a in B]))
