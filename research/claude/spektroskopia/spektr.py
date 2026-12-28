# Claude, 29.12.2026: "spektroskopia" brzegów R(s,t)-1. Sondy: widmo A (liczba różnych wartości = ostrość prążków),
# statystyka odstępów poziomów <r> (Poisson 0.386, GOE 0.531), lokalizacja (IPR wektorów własnych; rozciągnięty = 1/n),
# drgania (Laplasjan: przerwa λ2/średni stopień i udział miękkich modów λ < średni stopień/4).
# Kontrola: grafy losowe o tym samym ciągu stopni (zamiany krawędzi), po 3 na graf, do 2000 grafów na rodzinę.
import sys, gzip, random, numpy as np, networkx as nx
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n)); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def miary(A):
    n = len(A); w, V = np.linalg.eigh(A); d = A.sum(1)
    rozne = len(np.unique(np.round(w, 6)))
    x = np.sort(w)[:-1]; sp = np.diff(x); sp = sp[sp > 1e-6]   # bez największej, bez zdegenerowanych
    r = np.mean([min(a, b) / max(a, b) for a, b in zip(sp, sp[1:])]) if len(sp) > 2 else float('nan')
    ipr = np.mean((V ** 4).sum(0)) * n                         # 1 = całkiem rozciągnięte
    L = np.diag(d) - A; lw = np.sort(np.linalg.eigvalsh(L)); dm = d.mean()
    return rozne / n, r, ipr, lw[1] / dm, np.mean(lw[1:] < dm / 4)
def losowy(A, rng):
    G = nx.from_numpy_array(A); m = G.number_of_edges()
    try: nx.double_edge_swap(G, nswap=4 * m, max_tries=100 * m, seed=rng.randrange(10**9))
    except Exception: pass
    return nx.to_numpy_array(G, nodelist=range(len(A)))
D = sys.argv[1]; rng = random.Random(1)
print("rodzina | grafów | różne wartości/n | <r> | IPR·n | λ2/d̄ | miękkie mody || kontrola: różne/n | <r> | IPR·n | λ2/d̄ | miękkie")
for nm, f in [('(3,3) C5', None), ('(3,4)', 'r34_8.g6'), ('(3,5)', 'r35_13.g6'), ('(3,6)', 'r36_17.g6'), ('(3,7)', 'r37_22.g6'),
              ('(3,8)', 'r38_27.g6.gz'), ('(3,9)', 'r39_35.g6'), ('(4,4)', 'r44_17.g6'), ('(4,5)', 'r45_24.g6.gz'),
              ('(4,6)*', 'r46_35some.g6'), ('(5,5)*', 'r55_42some.g6')]:
    lines = ['Dhc'] if f is None else [l.strip() for l in (gzip.open if f.endswith('.gz') else open)(D + '/' + f, 'rt') if l.strip()]
    if len(lines) > 2000: lines = rng.sample(lines, 2000)
    M = []; K = []
    for l in lines:
        A = g6(l); M.append(miary(A))
        for _ in range(3): K.append(miary(losowy(A, rng)))
    m = np.nanmean(M, 0); k = np.nanmean(K, 0)
    print(f"{nm} | {len(lines)} | {m[0]:.3f} | {m[1]:.3f} | {m[2]:.2f} | {m[3]:.3f} | {m[4]:.3f} || {k[0]:.3f} | {k[1]:.3f} | {k[2]:.2f} | {k[3]:.3f} | {k[4]:.3f}", flush=True)
print("* katalog częściowy; dla rodzin > 2000 grafów losowa próbka 2000 (ziarno 1).")
