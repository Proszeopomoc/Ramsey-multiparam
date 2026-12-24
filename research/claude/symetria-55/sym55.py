# Autor: Claude, 22.12.2026. Czy istnieje kolorowanie (s,t) na n wierzchołkach z automorfizmem rzędu p
# o k cyklach długości p (reszta punktów stałych)? Zmienne = orbity krawędzi; SAT/UNSAT rozstrzyga istnienie.
# Kalibracja na (3,7,22) w ../symetria-37/. Użycie: python3 sym55.py s t n p k [plik.cnf] [--sb]
import sys, itertools, time, json
from pysat.solvers import Cadical153
args = [a for a in sys.argv[1:] if not a.startswith('--')]
s, t, n, p, k = map(int, args[:5]); out = args[5] if len(args) > 5 else None
assert p * k <= n
sig = list(range(n))
for c in range(k):
    for j in range(p): sig[c*p + j] = c*p + (j+1) % p
orb = {}; nv = 0
for i in range(n):
    for j in range(i+1, n):
        if (i, j) in orb: continue
        nv += 1; a, b = i, j
        while True:
            orb[(min(a, b), max(a, b))] = nv
            a, b = sig[a], sig[b]
            if (min(a, b), max(a, b)) == (i, j): break
E = lambda a, b: orb[(min(a, b), max(a, b))]
t0 = time.time(); seen = set()
for size, sign in ((s, -1), (t, 1)):
    for Q in itertools.combinations(range(n), size):
        seen.add(tuple(sorted({sign * E(a, b) for a, b in itertools.combinations(Q, 2)})))
cl = [list(c) for c in seen]
if s == t: cl.append([1])          # zamiana kolorów zachowuje problem przy s = t
if p == 2 and k >= 2 and '--sb' in sys.argv:
    # Łamanie symetrii centralizatora inwolucji (pary (2c, 2c+1)). (1) Zamiana bliźniaków w parze a ≠ 0 zamienia
    # B_a = kolor(0, 2a) z C_a = kolor(0, 2a+1) i nie zmienia tych wartości dla innych par: wolno żądać B_a >= C_a.
    # (2) Przestawienie par 1..k-1 zachowuje (1): wolno je posortować po typie t_a = B_a + C_a ∈ {0,1,2}.
    Bv = lambda a: E(0, 2*a); Cv = lambda a: E(0, 2*a + 1)
    for a in range(1, k): cl.append([Bv(a), -Cv(a)])
    for a in range(1, k - 1):
        cl.append([-Bv(a), Bv(a + 1)]); cl.append([-Cv(a), Cv(a + 1)])
tb = time.time() - t0
if out:
    open(out, "w").write(f"p cnf {nv} {len(cl)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cl))
sol = Cadical153(bootstrap_with=cl); r = sol.solve()
print(json.dumps({"s": s, "t": t, "n": n, "p": p, "k": k, "stale": n - p*k, "zmiennych": nv, "klauzul": len(cl),
                  "budowa_s": round(tb, 1), "czas_s": round(time.time() - t0, 1), "wynik": "SAT" if r else "UNSAT", "sb": "--sb" in sys.argv}), flush=True)
