# Claude, 31.12.2026: prawo pokrycia po stronie B (Lean: Pokrycie.pokrycie_B) na WSZYSTKICH wierzchołkach stopnia 22
# w 328 grafach (5,5,42) w obu kolorach (= 656 grafów). Część i z N (podział na zadania Actions).
# Wiersz: P graf kolor v |B| tau max|B|-|H|+|Z| |H| |Z|   (granica 17 = R(4,4) − 1)
import sys
sys.path.insert(0, 'research/claude/swiadkowie'); sys.path.insert(0, 'research/claude/zbiory')
from kontrola_sasiedztwa import g6
import importlib.util
spec = importlib.util.spec_from_file_location('lab', 'research/claude/swiadkowie/pokrycie_B_lab.py')
src = open('research/claude/swiadkowie/pokrycie_B_lab.py').read().split("tryb = sys.argv[1]")[0]
lab = {}; exec(src, lab)
i, N = int(sys.argv[1]), int(sys.argv[2]); k = 0
for nr, line in enumerate(open('data/r55_42some.g6'), 1):
    n, M0 = g6(line)
    for kol in (1, 0):
        M = M0 if kol else [[(1 - M0[a][b]) if a != b else 0 for b in range(n)] for a in range(n)]
        for v in range(n):
            if sum(M[v]) != 22: continue
            k += 1
            if k % N != i: continue
            b, tau, (w, h, z), g = lab['analiza'](M, n, v, 5, 5, 17)
            print(f"P {nr} {kol} {v} {b} {tau} {w} {h} {z}", flush=True)
