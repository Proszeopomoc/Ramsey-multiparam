# Claude, 29.12.2026: „tablica okresowa”. Atom = sąsiedztwo wierzchołka v w jednym kolorze. Czerwone sąsiedztwo
# (indukowane kolorowanie) musi być dobre dla (s-1,t), niebieskie dla (s,t-1): atomy są obiektami niższej rodziny.
# Sztywność atomu = udział par w sąsiedztwie, których przełożenie łamie reguły NIŻSZEJ rodziny (liczone tylko wewnątrz
# atomu, „jak drganie pojedynczego atomu”). Atomy trywialne (niższa rodzina z 2) pomijamy.
# Kalibracja na pełnych warstwach (3,5),(3,6),(4,4) [(3,4) ma same atomy trywialne lub z (2,·)], test na ślepo
# na brzegach (3,7),(3,8),(3,9),(4,5), odwrócenie dla (5,5,42). Zmienna x = d/(R-1).
import sys, gzip, glob, random, numpy as np
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n), dtype=np.int8); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def klika(M, S, k):  # czy w zbiorze S (lista) jest klika rozmiaru k w M
    if k <= 0: return True
    if len(S) < k: return False
    for i, v in enumerate(S):
        if klika(M, [u for u in S[i + 1:] if M[v, u]], k - 1): return True
    return False
def sztywnosc_atomu(H, s, t):   # H: czerwone wewnątrz atomu; reguły: brak czerwonego K_s, niebieskiego K_t
    m = len(H); Bh = 1 - H - np.eye(m, dtype=np.int8); tw = 0; par = 0
    for x in range(m):
        for y in range(x + 1, m):
            par += 1
            if H[x, y]:   # czerwona -> niebieska: niebieski K_t przez xy?
                S = [w for w in range(m) if Bh[x, w] and Bh[y, w]]; tw += klika(Bh, S, t - 2)
            else:
                S = [w for w in range(m) if H[x, w] and H[y, w]]; tw += klika(H, S, s - 2)
    return tw / par if par else np.nan
def cecha(A, s, t):
    n = len(A); B = 1 - A - np.eye(n, dtype=np.int8); val = []
    for v in range(n):
        for M, (ss, tt) in ((A, (s - 1, t)), (B, (s, t - 1))):
            if min(ss, tt) < 3: continue
            N = np.nonzero(M[v])[0]
            if len(N) < 2: continue
            H = A[np.ix_(N, N)]; val.append(sztywnosc_atomu(H, ss, tt))
    return float(np.mean(val))
rng = random.Random(7); D = sys.argv[1]
def warstwa(p, s, t, ile):
    L = [l.strip() for l in (gzip.open if p.endswith('.gz') else open)(p, 'rt') if l.strip()]
    if len(L) > ile: L = rng.sample(L, ile)
    return float(np.mean([cecha(g6(l), s, t) for l in L]))
FAM = {'35': (3, 5, 14), '36': (3, 6, 18), '44': (4, 4, 18)}; rows = []
for fam, (s, t, RR) in FAM.items():
    for n in range(6, RR):
        p = glob.glob(f'{D}/mckay/r{fam}_{n}.g6*')
        if p: v = warstwa(p[0], s, t, 300); rows.append(dict(fam=fam, n=n, d=RR - 1 - n, x=(RR - 1 - n) / (RR - 1), f=v)); print(f"({s},{t}) n={n} d={RR-1-n}: sztywność atomów {v:.4f}", flush=True)
e = []
for fam in FAM:
    tr = [r for r in rows if r['fam'] != fam]; te = [r for r in rows if r['fam'] == fam]
    p = np.polyfit([r['x'] for r in tr], [r['f'] for r in tr], 3); e += [abs(np.polyval(p, r['x']) - r['f']) for r in te]
roz = np.std([r['f'] for r in rows]); p = np.polyfit([r['x'] for r in rows], [r['f'] for r in rows], 3)
print(f"\nbłąd zostaw-rodzinę {np.mean(e):.4f}, rozrzut {roz:.4f}, stosunek {np.mean(e)/roz:.2f}")
print("krzywa przy x = 0, 0.05, 0.1, 0.2, 0.4: " + ", ".join(f"{np.polyval(p, x):.4f}" for x in (0, .05, .1, .2, .4)))
lo, hi = min(np.polyval(p, x) for x in np.linspace(0, .5, 51)), max(np.polyval(p, x) for x in np.linspace(0, .5, 51))
for nm, (f, s, t, n, Rt) in {'(3,7)': ('r37_22.g6', 3, 7, 22, 23), '(3,8)': ('r38_27.g6.gz', 3, 8, 27, 28), '(3,9)': ('r39_35.g6', 3, 9, 35, 36),
                             '(4,5)': ('r45_24.g6.gz', 4, 5, 24, 25), '(5,5)*': ('r55_42some.g6', 5, 5, 42, None)}.items():
    v = warstwa(f'{D}/{f}', s, t, 150)
    best = min(range(n + 1, n + 8), key=lambda RR: abs(np.polyval(p, (RR - 1 - n) / (RR - 1)) - v))
    poza = '' if lo <= v <= hi else '  [POZA ZAKRESEM KRZYWEJ: odwrócenie bez znaczenia]'
    print(f"{nm}: sztywność atomów {v:.4f} → R = {best}" + (f" (prawdziwe {Rt}, {'TRAFIONE' if best == Rt else f'błąd {best - Rt:+d}'})" if Rt else "") + poza, flush=True)
