# Claude, 29.12.2026: zapas tożsamości (Goodman + liczenie trójkątów w sąsiedztwach) dla hipotetycznego (5,5)-dobrego K_n.
# Dla wierzchołka o stopniu czerwonym d: czerwone sąsiedztwo to graf (4,5) na d wierzchołkach, niebieskie na n-1-d.
# Tożsamość: sum_v [ e_R(N_R(v)) + e_B(N_B(v)) + 1.5 d_v (n-1-d_v) ] = 3*C(n,3)   (to jest "excess = 0" Angeltveita-McKaya).
# Sprzeczność, jeśli 3C(n,3) < n*min_d lo(d) albo > n*max_d hi(d). Zapas = odległość od sprzeczności.
# Wejście: plik z liniami "r emin emax" (granice krawędzi grafów (4,5) na r wierzchołkach; emin<=prawdziwe, emax>=prawdziwe).
import sys
from math import comb
B = {}
for l in open(sys.argv[1]):
    if l.strip() and not l.startswith('#'):
        r, a, b = map(int, l.split()[:3]); B[r] = (a, b)
for n in map(int, sys.argv[2:]):
    D = [d for d in range(n) if d in B and n - 1 - d in B]
    tot = 3 * comb(n, 3)
    lo = {d: B[d][0] + B[n-1-d][0] + 1.5 * d * (n-1-d) for d in D}
    hi = {d: B[d][1] + B[n-1-d][1] + 1.5 * d * (n-1-d) for d in D}
    print(f"n={n}: dozwolone stopnie {D[0]}..{D[-1]}, 3C(n,3)={tot}, srednio na wierzcholek {tot/n:.2f}")
    for d in D: print(f"   d={d}: przedzial na wierzcholek [{lo[d]:.1f}, {hi[d]:.1f}]")
    print(f"   zapas dolny {tot - n*min(lo.values()):.1f}, zapas gorny {n*max(hi.values()) - tot:.1f}  (ujemny = sprzecznosc)")
    # stopnie, które same w sobie nie mogą wystąpić wszędzie, ale mogą się mieszać — zapas mierzy całość
