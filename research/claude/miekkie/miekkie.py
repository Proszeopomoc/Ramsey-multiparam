# Claude, 29.12.2026: krawędzie miękkie a „wypełnienie wewnętrzne”. Twierdzenie (Lean, Miekkie.lean): czerwona krawędź uv
# dobrego (S,T)-kolorowania jest miękka ⇔ wspólne niebieskie sąsiedztwo W nie ma niebieskiej K_{T−2}, tzn. W jest dobre dla
# rodziny wewnętrznej (S, T−2); niebieska analogicznie z (S−2, T). Wypełnienie κ = |W| / R_wewn (κ ≥ 1 ⇒ twarda na pewno).
# Pomiar na warstwach pełnych (3,4),(3,5),(3,6),(4,4) i brzegach (3,7),(3,8),(3,9),(4,5),(4,6)*,(5,5)*:
# udział miękkich φ, średnie κ, udział twardych „z samego rozmiaru” (κ ≥ 1), sprawdzenie twierdzenia z bezpośrednim przełożeniem.
import sys, gzip, glob, random, numpy as np
RR = {}
def put(a, b, v): RR[(a, b)] = RR[(b, a)] = v
for x in range(1, 40): put(1, x, 1); put(2, x, x)
for t, v in zip(range(3, 10), [6, 9, 14, 18, 23, 28, 36]): put(3, t, v)
put(4, 4, 18); put(4, 5, 25)
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n), dtype=np.int8); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def klika(M, S, k):
    if k <= 0: return True
    if len(S) < k: return False
    for i, v in enumerate(S):
        if klika(M, [u for u in S[i + 1:] if M[v, u]], k - 1): return True
    return False
def miary(A, s, t, rng, spr):
    n = len(A); B = 1 - A - np.eye(n, dtype=np.int8); soft = 0; kap = []; cert = 0; m = 0; zgod = [0, 0]
    Rr, Rb = RR[(s, t - 2)], RR[(s - 2, t)]
    for u in range(n):
        for v in range(u + 1, n):
            m += 1
            if A[u, v]: W = [w for w in range(n) if B[u, w] and B[v, w]]; ms = not klika(B, W, t - 2); k = len(W) / Rr
            else: W = [w for w in range(n) if A[u, w] and A[v, w]]; ms = not klika(A, W, s - 2); k = len(W) / Rb
            soft += ms; kap.append(k); cert += k >= 1
            if spr and rng.random() < 0.02:   # sprawdzenie twierdzenia: przełożenie bezpośrednie
                A2 = A.copy(); A2[u, v] = A2[v, u] = 1 - A2[u, v]; B2 = 1 - A2 - np.eye(n, dtype=np.int8)
                if A[u, v]: zle = klika(B2, [w for w in range(n) if B2[u, w] and B2[v, w]], t - 2)
                else: zle = klika(A2, [w for w in range(n) if A2[u, w] and A2[v, w]], s - 2)
                zgod[0] += 1; zgod[1] += (ms == (not zle))
    return soft / m, float(np.mean(kap)), cert / m, zgod
rng = random.Random(12); D = sys.argv[1]
def warstwa(p, s, t, ile=400):
    L = [l.strip() for l in (gzip.open if p.endswith('.gz') else open)(p, 'rt') if l.strip()]
    if len(L) > ile: L = rng.sample(L, ile)
    M = [miary(g6(l), s, t, rng, True) for l in L]
    return np.mean([x[0] for x in M]), np.mean([x[1] for x in M]), np.mean([x[2] for x in M]), sum(x[3][0] for x in M), sum(x[3][1] for x in M)
FAM = {'34': (3, 4, 9), '35': (3, 5, 14), '36': (3, 6, 18), '44': (4, 4, 18)}; rows = []
print("rodzina | n | d | φ miękkie | κ średnie | twarde z rozmiaru | sprawdzenie twierdzenia (zgodne/próby)")
for fam, (s, t, R) in FAM.items():
    for n in range(6, R):
        p = glob.glob(f'{D}/mckay/r{fam}_{n}.g6*')
        if not p: continue
        phi, kap, cert, z0, z1 = warstwa(p[0], s, t)
        rows.append(dict(fam=fam, n=n, d=R - 1 - n, x=(R - 1 - n) / (R - 1), phi=phi, kap=kap, cert=cert))
        print(f"({s},{t}) | {n} | {R-1-n} | {phi:.4f} | {kap:.3f} | {cert:.3f} | {z1}/{z0}", flush=True)
TEST = {'(3,7)': ('r37_22.g6', 3, 7, 22, 23), '(3,8)': ('r38_27.g6.gz', 3, 8, 27, 28), '(3,9)': ('r39_35.g6', 3, 9, 35, 36),
        '(4,5)': ('r45_24.g6.gz', 4, 5, 24, 25), '(4,6)*': ('r46_35some.g6', 4, 6, 35, None), '(5,5)*': ('r55_42some.g6', 5, 5, 42, None)}
TV = {}
for k, (f, s, t, n, Rt) in TEST.items():
    if (s, t - 2) not in RR or (s - 2, t) not in RR: put(4, 4, 18)
    phi, kap, cert, z0, z1 = warstwa(f'{D}/{f}', s, t, 300); TV[k] = (phi, kap, cert, n, Rt)
    print(f"{k} brzeg? | {n} | {'0' if Rt else '?'} | {phi:.4f} | {kap:.3f} | {cert:.3f} | {z1}/{z0}", flush=True)
def lofo(var, feat):
    e = []
    for fam in FAM:
        tr = [r for r in rows if r['fam'] != fam]; te = [r for r in rows if r['fam'] == fam]
        p = np.polyfit([r[var] for r in tr], [r[feat] for r in tr], 3); e += [abs(np.polyval(p, r[var]) - r[feat]) for r in te]
    return np.mean(e) / np.std([r[feat] for r in rows])
print(f"\nsklejenie φ: w zmiennej x = d/(R−1) błąd/rozrzut {lofo('x', 'phi'):.3f}; w zmiennej κ {lofo('kap', 'phi'):.3f}")
print(f"sklejenie κ w x: błąd/rozrzut {lofo('x', 'kap'):.3f}")
p = np.polyfit([r['x'] for r in rows], [r['kap'] for r in rows], 3)
print("odwrócenie κ(x) na ślepo:")
for k, (phi, kap, cert, n, Rt) in TV.items():
    best = min(range(n + 1, n + 8), key=lambda RR_: abs(np.polyval(p, (RR_ - 1 - n) / (RR_ - 1)) - kap))
    print(f"  {k}: κ = {kap:.3f} → R = {best}" + (f" (prawdziwe {Rt})" if Rt else ""))
