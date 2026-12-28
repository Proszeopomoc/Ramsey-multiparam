# Hipoteza Riemanna dla dzety Ihary (Claude i M. Machura, 28.12.2026).
# Dla grafu G (tu: czerwony graf kolorowania i osobno niebieski) macierz bez cofania B ma wartości własne równe
# wartościom własnym macierzy 2n×2n [[A, I−D], [I, 0]] (wzór Ihary–Bassa) oraz ±1. Graf spełnia „hipotezę Riemanna”
# (Ramanujan w sensie nieregularnym), gdy każda nietrywialna wartość własna ma |λ| ≤ √ρ, ρ = największa wartość własna.
# Miara: δ = max |λ_nietryw| / √ρ  (δ ≤ 1 ⇔ hipoteza Riemanna dla dzety Ihary). Porównanie z losowymi grafami G(n,1/2).
import sys, gzip, random, numpy as np
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n)); k = 0
    for j in range(1, n):
        for i in range(j): A[i, j] = A[j, i] = bits[k]; k += 1
    return A
def delta(A):
    n = len(A); D = np.diag(A.sum(1)); I = np.eye(n)
    M = np.block([[A, I - D], [I, np.zeros((n, n))]])
    ev = np.linalg.eigvals(M); rho = max(ev.real)
    rest = sorted(ev, key=lambda z: -abs(z))
    rest = [z for z in rest if abs(z - rho) > 1e-6 and abs(abs(z) - 1) > 1e-6]   # bez ρ i ±1
    return max(abs(z) for z in rest) / np.sqrt(rho) if rest else 0.0
def stats(name, mats):
    ds = [delta(A) for A in mats] + [delta(1 - A - np.eye(len(A))) for A in mats]
    print(f"{name}: grafów {len(mats)} (czerwone i niebieskie), δ min {min(ds):.3f} średnio {np.mean(ds):.3f} maks {max(ds):.3f}, "
          f"spełnia RH (δ ≤ 1): {100*np.mean([d <= 1 + 1e-9 for d in ds]):.0f}%")
def load(path, limit=None, seed=1):
    op = gzip.open if path.endswith('.gz') else open
    L = [l.strip() for l in op(path, 'rt') if l.strip()]
    if limit and len(L) > limit: random.Random(seed).shuffle(L); L = L[:limit]
    return [g6(l) for l in L]
def paley(p):
    q = {(x * x) % p for x in range(1, p)}
    return np.array([[1.0 if i != j and (i - j) % p in q else 0.0 for j in range(p)] for i in range(p)])
D = sys.argv[1]
stats('Paley P5, P13, P17, P29, P37, P41, P101', [paley(p) for p in (5, 13, 17, 29, 37, 41, 101)])
for nm, f, lim in [('(3,5) n=13', 'r35_13.g6', None), ('(4,4) n=17', 'r44_17.g6', None), ('(3,6) n=17', 'r36_17.g6', None),
                   ('(3,7) n=22', 'r37_22.g6', None), ('(3,8) n=27 (próbka 300)', 'r38_27.g6.gz', 300), ('(3,9) n=35', 'r39_35.g6', None),
                   ('(4,5) n=24 (próbka 300)', 'r45_24.g6.gz', 300), ('(4,6) n=35', 'r46_35some.g6', None), ('(5,5) n=42 (328 klas)', 'r55_42some.g6', None)]:
    stats(nm, load(D + '/' + f, lim))
rng = np.random.default_rng(7)
for n in (17, 24, 42):
    mats = []
    for _ in range(100):
        U = np.triu((rng.random((n, n)) < 0.5).astype(float), 1); mats.append(U + U.T)
    stats(f'losowe G({n},1/2), 100 sztuk', mats)

# Kontrola uczciwa: grafy losowe o TYCH SAMYCH stopniach (zamiany par krawędzi), dla każdego grafu (5,5,42) i (4,5,24).
def swap_random(A, iters, rng):
    A = A.copy(); n = len(A); E = [(i, j) for i in range(n) for j in range(i + 1, n) if A[i, j]]
    for _ in range(iters):
        a, b = rng.integers(len(E), size=2)
        (u, v), (x, y) = E[a], E[b]
        if rng.random() < 0.5: x, y = y, x
        if len({u, v, x, y}) < 4 or A[u, x] or A[v, y]: continue
        A[u, v] = A[v, u] = A[x, y] = A[y, x] = 0; A[u, x] = A[x, u] = A[v, y] = A[y, v] = 1
        E[a] = (min(u, x), max(u, x)); E[b] = (min(v, y), max(v, y))
    return A
rng2 = np.random.default_rng(11)
for nm, f, lim in [('(5,5) n=42', 'r55_42some.g6', 100), ('(4,5) n=24', 'r45_24.g6.gz', 100), ('(3,8) n=27', 'r38_27.g6.gz', 100)]:
    G = load(D + '/' + f, lim, seed=3); lepsze = 0; dg = []; dr = []
    for A in G:
        a = delta(A); r = delta(swap_random(A, 20 * int(A.sum()), rng2)); dg.append(a); dr.append(r); lepsze += a < r
    print(f"{nm}: δ grafu brzegowego średnio {np.mean(dg):.4f}, losowego o tych samych stopniach {np.mean(dr):.4f}; "
          f"graf brzegowy bliżej RH w {lepsze}/{len(G)} parach")
