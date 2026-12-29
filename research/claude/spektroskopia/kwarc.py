# Claude, 29.12.2026: (1) "efekt piezo" dla rodzin przekątnych (symetria odbicia = zamiana kolorów).
# Polaryzacja P = (trójkąty czerwone - niebieskie). Nacisk = przełożenie krawędzi e. Zmiana P przy przełożeniu e:
# dla czerwonej -c(e), dla niebieskiej +c(e), c(e) = wspólni sąsiedzi u,v w kolorze e + wspólni w kolorze przeciwnym.
# Współczynnik piezo d = (średnia ΔP po niebieskich + średnia ΔP po czerwonych) / średnie c; d = 0 dla grafu samodopełniającego.
# Wersja K4: c4(e) = trójkąty w czerwonym wspólnym sąsiedztwie + w niebieskim. Kontrola: losowe o tych samych stopniach.
# (2) pryzmat K4: fluktuacja liczby K4 przy wierzchołku (oba kolory) w modach A; udział skrajnych ćwiartek (losowo ≈ 0.5).
import sys, gzip, glob, random, numpy as np, networkx as nx
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n)); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def losowy(A, rng):
    G = nx.from_numpy_array(A); m = G.number_of_edges()
    try: nx.double_edge_swap(G, nswap=4 * m, max_tries=100 * m, seed=rng.randrange(10**9))
    except Exception: pass
    return nx.to_numpy_array(G, nodelist=range(len(A)))
def piezo(A):
    n = len(A); B = 1 - A - np.eye(n); CA = A @ A; CB = B @ B
    TA = np.zeros((n, n)); TB = np.zeros((n, n))   # trójkąty we wspólnym sąsiedztwie (dla K4)
    for u in range(n):
        for v in range(u + 1, n):
            m = A[u] * A[v]; TA[u, v] = m @ A @ m / 2; m = B[u] * B[v]; TB[u, v] = m @ B @ m / 2
    iu = np.triu_indices(n, 1); red = A[iu] == 1
    out = []
    for c in (CA[iu] + CB[iu], TA[iu] + TB[iu]):
        if c.mean() == 0 or red.all() or (~red).all(): out.append(np.nan); continue
        out.append((c[~red].mean() - c[red].mean()) / c.mean())
    return out
def k4v(M):
    n = len(M); x = np.zeros(n)
    for v in range(n):
        N = M[v] == 1; S = M[np.ix_(N, N)]; x[v] = np.trace(S @ S @ S) / 6
    return x
def pryzmat4(A):
    n = len(A); B = 1 - A - np.eye(n); w, V = np.linalg.eigh(A)
    x = k4v(A) + k4v(B); x = x - x.mean()
    if np.allclose(x, 0): return np.nan
    c = (V.T @ x) ** 2; c = c[:-1] / c[:-1].sum(); q = max(1, len(c) // 4)
    return c[-q:].sum() + c[:q].sum()
rng = random.Random(5); D = sys.argv[1]
def czytaj(p):
    L = [l.strip() for l in (gzip.open if p.endswith('.gz') else open)(p, 'rt') if l.strip()]
    return rng.sample(L, 600) if len(L) > 600 else L
print("A. Efekt piezo (rodziny przekątne). |d| trójkąty, |d| K4; kontrola")
for nm, p in [('(3,3) n=5 C5', None)] + [(f'(4,4) n={n}', f'{D}/mckay/r44_{n}.g6') for n in range(12, 18)] + [('(5,5) n=42*', f'{D}/r55_42some.g6')]:
    L = ['Dhc'] if p is None else czytaj(glob.glob(p + '*')[0])
    M = np.array([piezo(g6(l)) for l in L]); K = np.array([piezo(losowy(g6(l), rng)) for l in L[:200]])
    print(f"  {nm}: grafów {len(L)}; |d|3 = {np.nanmean(np.abs(M[:,0])):.4f}, |d|4 = {np.nanmean(np.abs(M[:,1])):.4f}; "
          f"udział z d=0: {100*np.mean(np.abs(M[:,0]) < 1e-9):.1f}% || kontrola |d|3 = {np.nanmean(np.abs(K[:,0])):.4f}, |d|4 = {np.nanmean(np.abs(K[:,1])):.4f}", flush=True)
print("B. Pryzmat K4: udział skrajnych ćwiartek widma (losowo ok. 0.5; mniej = wzór lokalny)")
for nm, f in [('(3,6)', 'r36_17.g6'), ('(3,7)', 'r37_22.g6'), ('(3,8)', 'r38_27.g6.gz'), ('(4,5)', 'r45_24.g6.gz'),
              ('(4,6)*', 'r46_35some.g6'), ('(5,5)*', 'r55_42some.g6')]:
    L = czytaj(f'{D}/{f}'); L = L[:300]
    M = np.nanmean([pryzmat4(g6(l)) for l in L]); K = np.nanmean([pryzmat4(losowy(g6(l), rng)) for l in L[:150]])
    print(f"  {nm}: grafów {len(L)}; skraje {M:.3f} || kontrola {K:.3f}", flush=True)
print("* katalog częściowy")
