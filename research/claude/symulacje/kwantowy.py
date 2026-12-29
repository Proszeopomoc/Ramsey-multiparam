# Claude, 29.12.2026: „światłowód” — kwantowe błądzenie po czerwonym grafie, U(t) = exp(-iAt). Najlepsze przeniesienie sygnału:
# F = max po t ∈ (0, 20] i parach u ≠ v z |U(t)_uv|^2 (F = 1: idealne przeniesienie stanu). Średnia po grafach, kontrola:
# losowe grafy o tym samym ciągu stopni.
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
def F(A):
    w, V = np.linalg.eigh(A); best = 0; n = len(A)
    for t in np.arange(0.05, 20.0001, 0.05):
        U = (V * np.exp(-1j * w * t)) @ V.T; P = np.abs(U) ** 2; np.fill_diagonal(P, 0); best = max(best, P.max())
    return best
rng = random.Random(10); D = sys.argv[1]
print("rodzina (faza) | grafów | najlepsze przeniesienie F | kontrola")
for nm, f in [('(3,5) kryształ', 'r35_13.g6'), ('(4,4) kryształ', 'r44_17.g6'), ('(3,9) kryształ', 'r39_35.g6'), ('(3,6) pośredni', 'r36_17.g6'),
              ('(3,7) szkło', 'r37_22.g6'), ('(3,8) szkło', 'r38_27.g6.gz'), ('(4,5) szkło', 'r45_24.g6.gz'), ('(5,5)* szkło', 'r55_42some.g6')]:
    L = [l.strip() for l in (gzip.open if f.endswith('.gz') else open)(f'{D}/{f}', 'rt') if l.strip()]
    if len(L) > 60: L = rng.sample(L, 60)
    a = np.mean([F(g6(l)) for l in L]); b = np.mean([F(losowy(g6(l), rng)) for l in L[:30] for _ in range(2)])
    print(f"{nm} | {len(L)} | {a:.3f} | {b:.3f}", flush=True)
