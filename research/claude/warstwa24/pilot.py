# Claude, 29.12.2026: warstwa „stopień 24” dla hipotetycznego (5,5)-kolorowania K43. Wierzchołek v ma czerwone sąsiedztwo H
# (24 wierzchołki) i niebieskie W (18). H jest dobrym (4,5)-kolorowaniem K24, więc należy do pełnego katalogu 352 366 grafów
# (R(4,5) = 25). Dla danego H: czy istnieją kolory krawędzi w W i między H a W, dające (5,5)-dobre kolorowanie K43?
# Klauzule: czerwona K5 bez v = czerwona klika S_H w H (|S_H| ≤ 3) + S_W ⊆ W; niebieska K5 bez v = niebieska klika w H
# (|S_H| ≤ 4) + S_W; niebieska K5 z v = niebieska K4 w W. (Czerwona K5 z v niemożliwa: H nie ma czerwonej K4.)
import sys, gzip, time, itertools, numpy as np
from pysat.solvers import Cadical153
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n), dtype=np.int8); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def kliki_wszystkie(M, kmax):
    n = len(M); out = {0: [()]}
    def rek(Q, cand):
        if len(Q) >= 1: out.setdefault(len(Q), []).append(tuple(Q))
        if len(Q) == kmax: return
        for i, v in enumerate(cand): rek(Q + [v], [u for u in cand[i + 1:] if M[v, u]])
    rek([], list(range(n))); return out
def instancja(H):
    nH, nW = 24, 18; Bh = 1 - H - np.eye(nH, dtype=np.int8); idx = {}
    def x(a, b):   # zmienna krawędzi (wierzchołki: H = 0..23, W = 24..41); prawda = czerwona
        if a > b: a, b = b, a
        return idx.setdefault((a, b), len(idx) + 1)
    W = list(range(nH, nH + nW)); cl = []
    red = kliki_wszystkie(H, 3); blue = kliki_wszystkie(Bh, 4)
    for kH, lista in ((k, red.get(k, [])) for k in range(0, 4)):
        for SH in lista:
            for SW in itertools.combinations(W, 5 - kH):
                lits = [-x(a, b) for a in SH for b in SW] + [-x(a, b) for a, b in itertools.combinations(SW, 2)]
                cl.append(lits)
    for kH, lista in ((k, blue.get(k, [])) for k in range(0, 5)):
        for SH in lista:
            for SW in itertools.combinations(W, 5 - kH):
                lits = [x(a, b) for a in SH for b in SW] + [x(a, b) for a, b in itertools.combinations(SW, 2)]
                if lits: cl.append(lits)
    for SW in itertools.combinations(W, 4): cl.append([x(a, b) for a, b in itertools.combinations(SW, 2)])   # niebieska K4 w W + v
    return cl, len(idx)
f, ile, limit = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
L = [l.strip() for l in (gzip.open if f.endswith('.gz') else open)(f, 'rt') if l.strip()]
start0 = time.time(); wyn = {'UNSAT': 0, 'SAT': 0, '?': 0}; czasy = []
for i, l in enumerate(L[:ile]):
    t0 = time.time(); cl, nv = instancja(g6(l)); t1 = time.time()
    with Cadical153(bootstrap_with=cl) as S:
        r = S.solve()
    t2 = time.time(); czasy.append(t2 - t1); wyn['SAT' if r else 'UNSAT'] += 1
    if i < 5 or r: print(f"  H{i}: zmiennych {nv}, klauzul {len(cl)}, budowa {t1-t0:.1f}s, SAT {t2-t1:.1f}s: {'SAT (!)' if r else 'UNSAT'}", flush=True)
    if time.time() - start0 > limit: break
print(f"warstwa 24: sprawdzono {sum(wyn.values())} grafów H: {wyn}; średni czas SAT {np.mean(czasy):.2f}s, maks {np.max(czasy):.2f}s", flush=True)
