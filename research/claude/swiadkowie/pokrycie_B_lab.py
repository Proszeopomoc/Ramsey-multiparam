# Claude, 31.12.2026: prawo pokrycia po stronie B (Lean: Pokrycie.pokrycie_B) na istniejących konfiguracjach.
# Zbiór (B ∖ H) ∪ Z, H trafia wszystkie czerwone K_{s-1} w B, Z ⊆ A "czyste" (brak czerwonej K_{s-1} i niebieskiej K_{t-1} przez Z)
# ⇒ |B| − |H| + |Z| ≤ R(s-1, t-1) − 1.  (5,5): R(4,4) − 1 = 17;  piętro (4,5): R(3,4) − 1 = 8.
# Dla każdego v liczymy τ (najmniejsze H) i największe czyste Z przy najlepszym H rozmiaru τ i τ+1; luz = granica − (|B| − |H| + |Z|).
import sys, gzip, itertools, collections
sys.path.insert(0, 'research/claude/zbiory')
from kontrola_sasiedztwa import g6
def kliki(M, U, kol, r): return [c for c in itertools.combinations(U, r) if all(M[a][b] == kol for a, b in itertools.combinations(c, 2))]
def czyste(M, Bp, Z, s, t):
    U = list(Bp) + list(Z); Zs = set(Z)
    for kol, r in ((1, s - 1), (0, t - 1)):
        for c in itertools.combinations(U, r):
            if Zs & set(c) and all(M[a][b] == kol for a, b in itertools.combinations(c, 2)): return False
    return True
def analiza(M, n, v, s, t, gran):
    A = [u for u in range(n) if M[v][u]]; B = [u for u in range(n) if u != v and not M[v][u]]
    Kr = [set(c) for c in kliki(M, B, 1, s - 1)]
    tau = next(k for k in range(len(B) + 1) if any(all(set(H) & c for c in Kr) for H in itertools.combinations(B, k)))
    najlepszy = None
    for k in (tau, tau + 1):
        for H in itertools.combinations(B, k):
            if not all(set(H) & c for c in Kr): continue
            Bp = [b for b in B if b not in H]
            kand = [a for a in A if czyste(M, Bp, [a], s, t)]
            mz = 0
            for r in range(len(kand), 0, -1):
                if any(czyste(M, Bp, Z, s, t) for Z in itertools.combinations(kand, r)): mz = r; break
            w = len(B) - k + mz
            if najlepszy is None or w > najlepszy[0]: najlepszy = (w, k, mz)
    return len(B), tau, najlepszy, gran
tryb = sys.argv[1]
if tryb == 'pietro45':
    roz = collections.Counter(); ile = 0; lim = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
    with gzip.open('data/r45_24.g6.gz', 'rt') as f:
        for line in f:
            n, M = g6(line)
            for v in range(n):
                if sum(M[v]) == 13 and ile < lim:
                    b, tau, (w, k, mz), g = analiza(M, n, v, 4, 5, 8); ile += 1
                    roz[(tau, w, k, mz)] += 1
    print(f"pietro (4,5), stopien 13, {ile} wierzcholkow, |B| = 10, granica R(3,4)-1 = 8")
    print("  (tau, max |B|-|H|+|Z|, |H|, |Z|) -> ile:", dict(sorted(roz.items())))
else:
    for line in open('data/r55_42some.g6'):
        n, M = g6(line); v = 39; break
    b, tau, (w, k, mz), g = analiza(M, n, v, 5, 5, 17)
    print(f"(5,5,42) graf 1, v = 39, stopien 22: |B| = {b}, tau(czerwone K4 w B) = {tau}, max |B|-|H|+|Z| = {w} (|H| = {k}, |Z| = {mz}), granica 17")
