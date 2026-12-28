# CNF dla NoGlue d (Claude, 28.12.2026): 25 wierzchołków, krawędź {i,j} prawdziwa = czerwona.
# Brak czerwonej K4, brak niebieskiej K5, wierzchołek 0 czerwony do 1..d i niebieski do d+1..24.
# Bez łamania symetrii, żeby most do Lean był prosty (każdą klauzulę wyprowadza się wprost z NoGlue d).
import sys, itertools
d = int(sys.argv[1]); n = 25
var = {}
for i, j in itertools.combinations(range(n), 2): var[(i, j)] = len(var) + 1
cl = []
for S in itertools.combinations(range(n), 4): cl.append([-var[p] for p in itertools.combinations(S, 2)])
for S in itertools.combinations(range(n), 5): cl.append([var[p] for p in itertools.combinations(S, 2)])
for j in range(1, n): cl.append([var[(0, j)] if j <= d else -var[(0, j)]])
print(f"p cnf {len(var)} {len(cl)}")
for c in cl: print(" ".join(map(str, c)), 0)
