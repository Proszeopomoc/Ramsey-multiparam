# Claude, 29.12.2026: (1) ukryty podział na bloki: przybliżony podział równomierny (equitable) na k bloków,
# znaleziony grupowaniem spektralnym (k-średnie na k wektorach własnych A o największych wartościach),
# defekt = średnia po wierzchołkach i blokach |liczba sąsiadów w bloku j - średnia w swoim bloku|, podzielona przez średni stopień.
# (2) pryzmat: lokalna cecha x_v (trójkąty czerwone i niebieskie przy v) rozłożona na mody własne A;
# udział energii w ćwiartce modów o najwyższych / najniższych wartościach własnych (bez modu największego).
# Kontrola: losowe grafy o tym samym ciągu stopni. Defekt 0 = dokładny podział równomierny ("komórka elementarna").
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
def losowy(A, rng):
    G = nx.from_numpy_array(A); m = G.number_of_edges()
    try: nx.double_edge_swap(G, nswap=4 * m, max_tries=100 * m, seed=rng.randrange(10**9))
    except Exception: pass
    return nx.to_numpy_array(G, nodelist=range(len(A)))
def kmeans(X, k, rng, it=40, rep=6):
    best = None
    for _ in range(rep):
        C = X[rng.sample(range(len(X)), k)]
        for _ in range(it):
            lab = np.argmin(((X[:, None] - C[None]) ** 2).sum(2), 1)
            C = np.array([X[lab == j].mean(0) if np.any(lab == j) else X[rng.randrange(len(X))] for j in range(k)])
        sse = ((X - C[lab]) ** 2).sum()
        if best is None or sse < best[0]: best = (sse, lab)
    return best[1]
def defekt(A, lab, k):
    d = A.sum(1).mean(); tot = 0.0
    for j in range(k):
        cnt = A[:, lab == j].sum(1)
        for b in range(k):
            m = lab == b
            if m.sum(): tot += np.abs(cnt[m] - cnt[m].mean()).sum()
    return tot / (len(A) * k * d)
def pryzmat(A):
    n = len(A); B = 1 - A - np.eye(n); w, V = np.linalg.eigh(A)
    out = []
    for M in (A, B):
        x = np.diag(M @ M @ M) / 2; x = x - x.mean()
        if np.allclose(x, 0): continue
        c = (V.T @ x) ** 2; c = c[:-1] / c[:-1].sum(); q = max(1, len(c) // 4)   # bez modu największego
        out.append((c[-q:].sum(), c[:q].sum()))
    return np.mean(out, 0) if out else (np.nan, np.nan)
def miary(A, rng):
    w, V = np.linalg.eigh(A); r = []
    for k in (2, 3, 4, 6):
        X = V[:, -k:]; r.append(defekt(A, kmeans(X, k, rng), k))
    return r + list(pryzmat(A))
Dd = sys.argv[1]; rng = random.Random(4)
print("rodzina | grafów | defekt k=2 | k=3 | k=4 | k=6 | pryzmat: wysokie λ | niskie λ || kontrola: k=2 | k=3 | k=4 | k=6 | wysokie | niskie")
for nm, f in [('(3,4)', 'r34_8.g6'), ('(3,5)', 'r35_13.g6'), ('(3,6)', 'r36_17.g6'), ('(3,7)', 'r37_22.g6'),
              ('(3,8)', 'r38_27.g6.gz'), ('(3,9)', 'r39_35.g6'), ('(4,4)', 'r44_17.g6'), ('(4,5)', 'r45_24.g6.gz'),
              ('(4,6)*', 'r46_35some.g6'), ('(5,5)*', 'r55_42some.g6')]:
    L = [l.strip() for l in (gzip.open if f.endswith('.gz') else open)(Dd + '/' + f, 'rt') if l.strip()]
    if len(L) > 1000: L = rng.sample(L, 1000)
    M = np.nanmean([miary(g6(l), rng) for l in L], 0)
    K = np.nanmean([miary(losowy(g6(l), rng), rng) for l in L[:300] for _ in range(2)], 0)
    print(f"{nm} | {len(L)} | " + " | ".join(f"{v:.3f}" for v in M) + " || " + " | ".join(f"{v:.3f}" for v in K), flush=True)
print("* katalog częściowy; próbka do 1000 grafów, kontrola 2 na graf dla pierwszych 300. Równomierny rozkład pryzmatu: ćwiartka ≈ 0.25.")
