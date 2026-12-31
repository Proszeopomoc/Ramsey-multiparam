# Claude, 31.12.2026: pilot v4 dla PrzypadekII (Lean: Czworka.PrzypadekII, brak43_24_z_czworki) — dobre K42, v czerwonego stopnia d,
# czerwone sąsiedztwo = ustalony graf G (4,5,d), niebieskie sąsiedztwo B = d+1..41, B ZAWIERA czerwoną K4.
# Wierzchołki B są wymienne (wszystkie ich krawędzie są zmiennymi), więc bez straty ogólności Q = pierwsze 4 wierzchołki B są czerwoną K4
# (6 krawędzi ustalonych jako czerwone). Do tego klauzule świadków twardości (jak -w w sklejanie24.py; Lean: Swiadek, Maksymalne).
# UNSAT dla każdego G z R(4,5,24) dowodzi PrzypadekII, a z nim (R(4,4) = 18) BrakStopnia43 24.
# Kontrola: dla d = 22 z B o 19 wierzchołkach czerwona K4 w B istnieje zawsze (R(4,4) = 18, brak niebieskiej K4) — musi wyjść SAT.
# Użycie: python sklejanie_k4.py G.g6 > f.cnf
import sys, itertools
from kontrola_sasiedztwa import g6
d, MG = g6(open(sys.argv[1]).readline())
N = 42; v = d; B = list(range(v + 1, N)); Q = B[:4]
var = {}; nv = 0; stale = {}
for i in range(N):
    for j in range(i + 1, N):
        if j < d: stale[(i, j)] = MG[i][j]
        elif i < d and j == v: stale[(i, j)] = 1
        elif i == v: stale[(i, j)] = 0
        elif i in Q and j in Q: stale[(i, j)] = 1          # czerwona K4 Q
        else: nv += 1; var[(i, j)] = nv
kl = []
for S in itertools.combinations(range(N), 5):
    E = list(itertools.combinations(S, 2))
    for kol in (1, 0):
        if any(e in stale and stale[e] != kol for e in E): continue
        zm = [var[e] for e in E if e in var]
        if not zm: raise SystemExit("jednobarwna K5 w części ustalonej — błąd danych")
        kl.append([-x if kol else x for x in zm])
T3 = [T for T in itertools.combinations(range(d), 3) if MG[T[0]][T[1]] and MG[T[0]][T[2]] and MG[T[1]][T[2]]]
swiadkowie = {}
for x in B:
    ys = []
    for T in T3:
        nv += 1; ys.append(nv); swiadkowie[(x, T)] = nv
        for t in T: kl.append([-nv, var[(t, x)]])
    kl.append(ys)
if __name__ == "__main__":
    print(f"p cnf {nv} {len(kl)}")
    for c in kl: print(" ".join(map(str, c)) + " 0")
