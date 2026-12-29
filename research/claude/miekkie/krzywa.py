# Claude, 29.12.2026: czy szansa miękkości zależy tylko od rodziny wewnętrznej i rozmiaru sąsiedztwa?
# Krawędź czerwona (S,T)-kolorowania: rodzina wewnętrzna (S, T−2) na wspólnym niebieskim sąsiedztwie W; niebieska: (S−2, T)
# na wspólnym czerwonym (z zamianą kolorów to ta sama rodzina co (T, S−2)). Normalizujemy rodzinę do (a,b), a ≤ b.
# σ_I(k) = P(miękka | rodzina wewnętrzna I, |W| = k), zbierane z wielu rodzin zewnętrznych. Odniesienie: g_I(k) = udział
# dobrych kolorowań K_k w rodzinie I wśród wszystkich 2^C(k,2) (z pełnych katalogów McKaya, Σ k!/|Aut|).
import sys, gzip, glob, random, math, numpy as np, pynauty
exec(open('research/claude/miekkie/miekkie.py').read().split('rng = random.Random(12)')[0])
def g6adj(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    a = {i: [] for i in range(n)}; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: a[i].append(j); a[j].append(i)
            k += 1
    return n, a
def udzial(fam, k, D):   # g_I(k) z pełnego katalogu warstwy k rodziny fam
    p = glob.glob(f'{D}/mckay/r{fam}_{k}.g6*')
    if not p: return None
    tot = 0.0
    for l in (gzip.open if p[0].endswith('.gz') else open)(p[0], 'rt'):
        l = l.strip()
        if not l: continue
        n, a = g6adj(l); _, g1, g2, _, _ = pynauty.autgrp(pynauty.Graph(n, adjacency_dict=a)); tot += math.factorial(n) / (g1 * 10 ** g2)
    return tot / 2 ** (k * (k - 1) // 2)
D = sys.argv[1]; rng = random.Random(13); S = {}
def zbierz(nazwa, p, s, t, ile):
    L = [l.strip() for l in (gzip.open if p.endswith('.gz') else open)(p, 'rt') if l.strip()]
    if len(L) > ile: L = rng.sample(L, ile)
    for l in L:
        A = g6(l); n = len(A); B = 1 - A - np.eye(n, dtype=np.int8)
        for u in range(n):
            for v in range(u + 1, n):
                if A[u, v]: W = [w for w in range(n) if B[u, w] and B[v, w]]; ms = not klika(B, W, t - 2); I = tuple(sorted((s, t - 2)))
                else: W = [w for w in range(n) if A[u, w] and A[v, w]]; ms = not klika(A, W, s - 2); I = tuple(sorted((s - 2, t)))
                if min(I) < 3: continue   # rodziny wewnętrzne trywialne pomijamy
                key = (I, len(W), nazwa); c = S.setdefault(key, [0, 0]); c[0] += ms; c[1] += 1
ZRODLA = [('(3,5) n=13', f'{D}/r35_13.g6', 3, 5), ('(3,5) n=11', f'{D}/mckay/r35_11.g6', 3, 5),
          ('(3,6) n=17', f'{D}/r36_17.g6', 3, 6), ('(3,6) n=15', glob.glob(f'{D}/mckay/r36_15.g6*')[0], 3, 6),
          ('(3,7) n=22', f'{D}/r37_22.g6', 3, 7), ('(3,8) n=27', f'{D}/r38_27.g6.gz', 3, 8), ('(3,9) n=35', f'{D}/r39_35.g6', 3, 9),
          ('(4,5) n=24', f'{D}/r45_24.g6.gz', 4, 5), ('(4,6)* n=35', f'{D}/r46_35some.g6', 4, 6), ('(5,5)* n=42', f'{D}/r55_42some.g6', 5, 5)]
for nazwa, p, s, t in ZRODLA: zbierz(nazwa, p, s, t, 300)
FAMI = {(3, 3): '33', (3, 4): '34', (3, 5): '35', (3, 6): '36', (4, 4): '44'}
for I in sorted({k[0] for k in S}):
    print(f"\nrodzina wewnętrzna {I}:")
    ks = sorted({k[1] for k in S if k[0] == I})
    for kk in ks:
        g = udzial(FAMI[I], kk, D) if I in FAMI else None
        wiersz = [f"{nm}: {S[(I, kk, nm)][0] / S[(I, kk, nm)][1]:.3f} ({S[(I, kk, nm)][1]})" for nm, *_ in ZRODLA if (I, kk, nm) in S]
        print(f"  |W|={kk:2d} | g_I(k) = {g if g is None else round(g, 4)} | " + "; ".join(wiersz), flush=True)
# --- prawo pola średniego: przewidywana liczba miękkich = Σ_k (liczba krawędzi z |W| = k) · g_I(k)
import itertools
def udzial_brute(I, k):   # dla małych k bez katalogu: przegląd wszystkich kolorowań K_k
    a, b = I; E = list(itertools.combinations(range(k), 2)); dobre = 0
    for mask in range(1 << len(E)):
        col = {e: (mask >> i) & 1 for i, e in enumerate(E)}
        def ma(kk, c):
            return any(all(col[(min(x, y), max(x, y))] == c for x, y in itertools.combinations(Q, 2)) for Q in itertools.combinations(range(k), kk))
        if not ma(a, 1) and not ma(b, 0): dobre += 1
    return dobre / (1 << len(E))
G = {}
def g(I, k):
    if (I, k) in G: return G[(I, k)]
    R_I = RR[I]
    if k >= R_I: v = 0.0
    elif I in FAMI and glob.glob(f'{D}/mckay/r{FAMI[I]}_{k}.g6*'): v = udzial(FAMI[I], k, D)
    elif k <= 6: v = udzial_brute(I, k)
    else: v = None
    G[(I, k)] = v; return v
print("\nPRAWO POLA ŚREDNIEGO: miękkie przewidziane Σ_k N_k·g_I(k) wobec zmierzonych (krawędzie z nietrywialną rodziną wewnętrzną)")
for nm, *_ in ZRODLA:
    pred = meas = tot = 0; brak = 0
    for (I, k, nn), (sm, cnt) in S.items():
        if nn != nm: continue
        gv = g(I, k); tot += cnt; meas += sm
        if gv is None: brak += cnt
        else: pred += cnt * gv
    if tot: print(f"  {nm}: zmierzone {meas/tot:.4f}, przewidziane {pred/tot:.4f}, stosunek {meas/pred if pred else float('nan'):.2f}" + (f" (bez g dla {brak} krawędzi)" if brak else ""), flush=True)
