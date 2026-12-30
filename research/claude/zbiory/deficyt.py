# Claude, 30.12.2026: „nauczyć się liczyć c” — widmo deficytów sklejania na rodzinach o pewnym R.
# Wierzchołek v grafu (s,t,n): czerwone sąsiedztwo to graf (s−1,t) na d wierzchołkach, niebieskie — graf (s,t−1) na n−1−d.
# Deficyty: a = R(s−1,t) − 1 − d, b = R(s,t−1) − 1 − (n−1−d) ≥ 0, a + b = R(s−1,t) + R(s,t−1) − 1 − n  (tożsamość).
# Przy n = R(s,t) − 1: a + b = c(s,t). Mierzymy, które rozkłady (a, b) faktycznie występują — „jak” sklejanie zużywa ładunek.
# Użycie: python deficyt.py s t plik.g6[.gz]
import sys, gzip, collections
R = {(1, t): 1 for t in range(1, 20)}
for t in range(1, 20): R[(t, 1)] = 1; R[(2, t)] = t; R[(t, 2)] = t
R.update({(3, 3): 6, (3, 4): 9, (4, 3): 9, (3, 5): 14, (5, 3): 14, (3, 6): 18, (6, 3): 18, (3, 7): 23, (7, 3): 23,
          (3, 8): 28, (8, 3): 28, (3, 9): 36, (9, 3): 36, (4, 4): 18, (4, 5): 25, (5, 4): 25, (5, 5): 43})
s, t, plik = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
op = gzip.open if plik.endswith(".gz") else open
ab = collections.Counter(); naGraf = collections.Counter(); N = 0; n = None
for l in op(plik, "rt"):
    l = l.strip()
    if not l: continue
    b6 = [ord(c) - 63 for c in l]; n = b6[0]; bits = []
    for x in b6[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    deg = [0] * n; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: deg[i] += 1; deg[j] += 1
            k += 1
    typy = set()
    for d in deg:
        a = R[(s - 1, t)] - 1 - d; b = R[(s, t - 1)] - 1 - (n - 1 - d)
        ab[(a, b)] += 1; typy.add((a, b))
    naGraf[tuple(sorted(typy))] += 1; N += 1
delta = R[(s - 1, t)] + R[(s, t - 1)] - 1 - n
print(f"rodzina ({s},{t},{n}): grafów {N}, R(s−1,t) = {R[(s-1,t)]}, R(s,t−1) = {R[(s,t-1)]}, a + b = {delta}"
      + (f" = c (n = R − 1)" if (s, t) in R and n == R[(s, t)] - 1 else ""))
tot = sum(ab.values())
print("rozkład (a, b) po wszystkich wierzchołkach:", {k: f"{v / tot:.4f}" for k, v in sorted(ab.items())})
print(f"wierzchołki z a = 0 (czerwone sąsiedztwo ekstremalne): {sum(v for k, v in ab.items() if k[0] == 0) / tot:.4f} | "
      f"z b = 0: {sum(v for k, v in ab.items() if k[1] == 0) / tot:.4f} | z a = b (równy podział): {sum(v for k, v in ab.items() if k[0] == k[1]) / tot:.4f}")
print("najczęstsze zestawy typów (a,b) w jednym grafie:", [(list(k), v) for k, v in naGraf.most_common(6)])
