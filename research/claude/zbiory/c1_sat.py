# Claude, 31.12.2026: pilot SAT dla hipotezy C1 (Lean: Beta656.HipotezaC1) przy ustalonym S.
# Dobre K42: v = 0, S = 1..s (ustalony graf (4,4) z katalogu, wszystkie krawędzie v–S niebieskie), A = następne d wierzchołków
# (czerwone do v), C = reszta (niebieskie do v). Zmienne: wszystkie pozostałe krawędzie. Klauzule: brak jednobarwnej K5.
# Dodatkowo (redundantne, z Lean: Pokrycie2.pokrycie_trojkat): dla niebieskiego trójkąta T ⊆ S i 4 wierzchołków A nie wszystkie są
# niebiesko połączone z całym T — wynika z K5, ale podaje solverowi strukturę.
# UNSAT dla danego S i d: S (z tym stopniem v) nie leży w niebieskim sąsiedztwie żadnego dobrego K42.
# Kontrola: S = 14-wierzchołkowy zbiór bez czerwonej K4 z niebieskiego sąsiedztwa wierzchołka znanego grafu (musi wyjść SAT).
# Użycie: python c1_sat.py S.g6 d > f.cnf
import sys, itertools
sys.path.insert(0, 'research/claude/zbiory')
from kontrola_sasiedztwa import g6
s, MS = g6(open(sys.argv[1]).readline()); d = int(sys.argv[2])
N = 42; v = 0; S = list(range(1, s + 1)); A = list(range(s + 1, s + 1 + d)); C = list(range(s + 1 + d, N))
stale = {}; var = {}; nv = 0
for i in range(N):
    for j in range(i + 1, N):
        if i == v: stale[(i, j)] = 1 if j in A else 0
        elif i in S and j in S: stale[(i, j)] = MS[i - 1][j - 1]
        else: nv += 1; var[(i, j)] = nv
kl = []
for Q in itertools.combinations(range(N), 5):
    E = list(itertools.combinations(Q, 2))
    for kol in (1, 0):
        if any(e in stale and stale[e] != kol for e in E): continue
        zm = [var[e] for e in E if e in var]
        if not zm: raise SystemExit("jednobarwna K5 w części ustalonej")
        kl.append([-x if kol else x for x in zm])
dod = 0
for T in itertools.combinations(S, 3):
    if any(MS[a - 1][b - 1] for a, b in itertools.combinations(T, 2)): continue
    for D in itertools.combinations(A, 4):
        kl.append([var[(min(a, t), max(a, t))] for a in D for t in T]); dod += 1
print(f"c C1: |S| = {s}, d = {d}, |C| = {len(C)}, klauzul pokrycia {dod}")
print(f"p cnf {nv} {len(kl)}")
for c in kl: print(" ".join(map(str, c)) + " 0")
