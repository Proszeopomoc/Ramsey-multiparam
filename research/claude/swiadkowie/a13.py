# Claude, 31.12.2026: czerwone sąsiedztwo pierwszego wierzchołka stopnia 13 w katalogu (4,5,24) — A piętra niżej, graf (3,5,13).
import gzip, sys
sys.path.insert(0, 'research/claude/zbiory')
from kontrola_sasiedztwa import g6, do_g6
with gzip.open('data/r45_24.g6.gz', 'rt') as f:
    for line in f:
        n, M = g6(line)
        v = next((u for u in range(n) if sum(M[u]) == 13), None)
        if v is not None:
            R = [u for u in range(n) if M[v][u]]; print(do_g6(13, [[M[a][b] for b in R] for a in R])); break
