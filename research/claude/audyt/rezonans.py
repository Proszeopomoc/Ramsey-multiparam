# Claude, 29.12.2026: „kwarc w zegarku” — czy częstotliwość własna grafu mówi, jak daleko jest brzeg (czyli R)?
# Kandydatki (bezwymiarowe): sztywność λ2(L)/d̄; przerwa 1 − λ2(A)/λ1(A); Ramanujan max|λ nietryw.|/λ1;
# rezonans piezo: środek ciężkości widma fluktuacji trójkątów (oba kolory) w modach A, / λ1.
# Kalibracja: pełne warstwy (3,4),(3,5),(3,6),(4,4) (n ≥ 6), zmienna x = d/(R−1). Test: (a) zostaw-rodzinę,
# (b) na ślepo na brzegach o znanym R: (3,7),(3,8),(3,9),(4,5); (c) odwrócenie dla (5,5,42). Jak w audycie entropii.
import sys, gzip, glob, random, numpy as np
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n)); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def cechy(A):
    n = len(A); d = A.sum(1); w, V = np.linalg.eigh(A); l1 = w[-1]
    L = np.diag(d) - A; lw = np.sort(np.linalg.eigvalsh(L))
    f = dict(sztyw=lw[1] / d.mean(), przerwa=1 - w[-2] / l1, raman=max(abs(w[-2]), abs(w[0])) / l1)
    B = 1 - A - np.eye(n); x = np.diag(A @ A @ A) / 2 + np.diag(B @ B @ B) / 2; x = x - x.mean()
    if np.allclose(x, 0): f['piezo'] = np.nan
    else:
        c = (V.T @ x) ** 2; c = c[:-1]; f['piezo'] = float((c * w[:-1]).sum() / c.sum() / l1)
    return f
rng = random.Random(6); D = sys.argv[1]
def warstwa(p):
    L = [l.strip() for l in (gzip.open if p.endswith('.gz') else open)(p, 'rt') if l.strip()]
    if len(L) > 800: L = rng.sample(L, 800)
    F = [cechy(g6(l)) for l in L]; return {k: float(np.nanmean([f[k] for f in F])) if not all(np.isnan(f[k]) for f in F) else np.nan for k in F[0]}
R = {'34': 9, '35': 14, '36': 18, '44': 18}; rows = []
for fam, RR in R.items():
    for n in range(6, RR):
        p = glob.glob(f'{D}/mckay/r{fam}_{n}.g6*')
        if p: rows.append(dict(fam=fam, n=n, d=RR - 1 - n, x=(RR - 1 - n) / (RR - 1), **warstwa(p[0])))
TEST = {'(3,7)': ('r37_22.g6', 22, 23), '(3,8)': ('r38_27.g6.gz', 27, 28), '(3,9)': ('r39_35.g6', 35, 36),
        '(4,5)': ('r45_24.g6.gz', 24, 25), '(5,5)*': ('r55_42some.g6', 42, None)}
TV = {k: warstwa(f'{D}/{f}') for k, (f, n, Rt) in TEST.items()}
print("warstwy kalibracji:", len(rows))
for feat in ['sztyw', 'przerwa', 'raman', 'piezo']:
    ok = [r for r in rows if not np.isnan(r[feat])]
    e = []
    for fam in R:
        tr = [r for r in ok if r['fam'] != fam]; te = [r for r in ok if r['fam'] == fam]
        if len(tr) > 4 and te:
            p = np.polyfit([r['x'] for r in tr], [r[feat] for r in tr], 3); e += [abs(np.polyval(p, r['x']) - r[feat]) for r in te]
    rozrzut = np.std([r[feat] for r in ok])
    p = np.polyfit([r['x'] for r in ok], [r[feat] for r in ok], 3)
    wyn = []
    for k, (f, n, Rt) in TEST.items():
        v = TV[k][feat]
        if np.isnan(v): wyn.append(f"{k}: brak"); continue
        best = min(range(n + 1, n + 8), key=lambda RR: abs(np.polyval(p, (RR - 1 - n) / (RR - 1)) - v))
        wyn.append(f"{k}: {v:.3f} → R={best}" + (f" (prawdziwe {Rt}, {'TRAFIONE' if best == Rt else f'błąd {best - Rt:+d}'})" if Rt else ""))
    print(f"\n{feat}: błąd zostaw-rodzinę {np.mean(e):.4f} przy rozrzucie cechy {rozrzut:.4f} (stosunek {np.mean(e)/rozrzut:.2f})")
    print("  krzywa przy x = 0, 0.05, 0.1, 0.2, 0.4: " + ", ".join(f"{np.polyval(p, x):.3f}" for x in (0, .05, .1, .2, .4)))
    for w_ in wyn: print("  " + w_)
print("\nwarstwy (rodzina, n, d, sztyw, przerwa, raman, piezo):")
for r in rows: print(f"  ({r['fam'][0]},{r['fam'][1]}) n={r['n']} d={r['d']}: " + " ".join(f"{r[k]:.3f}" for k in ['sztyw', 'przerwa', 'raman', 'piezo']))
