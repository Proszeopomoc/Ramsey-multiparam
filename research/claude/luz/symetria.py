# Claude, 29.12.2026: czy grafy z zerowym luzem w rodzinach szklanych są „kryształkami”? (pomysł M. Machury)
# Dla każdego grafu: L1 (liczba krawędzi miękkich), |Aut| i liczba orbit wierzchołków (pynauty).
# Porównujemy grupę L1 = 0 z resztą: mediana i średnia log2|Aut|, średnia liczba orbit, udział grafów
# wierzchołkowo-przechodnich (1 orbita); oraz korelacja Spearmana L1 z log|Aut| i z liczbą orbit w całej rodzinie.
import sys, gzip, math, itertools, numpy as np, pynauty
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n), dtype=np.int8); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def ma_klike(M, W, k):       # czy w zbiorze W jest klika rozmiaru k w grafie M
    if k <= 0: return True
    if len(W) < k: return False
    for i, v in enumerate(W):
        if ma_klike(M, [u for u in W[i + 1:] if M[v, u]], k - 1): return True
    return False
def L1(A, s, t):
    n = len(A); B = 1 - A - np.eye(n, dtype=np.int8); c = 0
    for u in range(n):
        for v in range(u + 1, n):
            if A[u, v]: W = [w for w in range(n) if B[u, w] and B[v, w]]; c += not ma_klike(B, W, t - 2)   # czerwona -> niebieska
            else: W = [w for w in range(n) if A[u, w] and A[v, w]]; c += not ma_klike(A, W, s - 2)       # niebieska -> czerwona
    return c
def aut(A):
    n = len(A); g = pynauty.Graph(n, adjacency_dict={u: [int(v) for v in np.nonzero(A[u])[0]] for u in range(n)})
    gen, grpsize1, grpsize2, orbits, norb = pynauty.autgrp(g)
    return grpsize1 * 10 ** grpsize2, norb
def ranks(x): return np.argsort(np.argsort(x)).astype(float)
s, t, plik, lim = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
op = gzip.open if plik.endswith('.gz') else open
D = []
for i, l in enumerate(x.strip() for x in op(plik, 'rt') if x.strip()):
    if i >= lim: break
    A = g6(l); a, o = aut(A); D.append((L1(A, s, t), math.log2(a), o))
D = np.array(D); n = len(g6(l))
for nazwa, m in (("L1 = 0", D[:, 0] == 0), ("L1 > 0", D[:, 0] > 0)):
    X = D[m]
    if len(X) == 0: print(f"({s},{t}) n={n} {nazwa}: brak grafów"); continue
    print(f"({s},{t}) n={n} {nazwa}: grafów {len(X)}, log2|Aut| średnio {X[:,1].mean():.2f} (mediana {np.median(X[:,1]):.2f}, max {X[:,1].max():.2f}), "
          f"orbit średnio {X[:,2].mean():.2f}, wierzchołkowo-przechodnich {int((X[:,2] == 1).sum())}")
if len(D) > 2:
    r1 = np.corrcoef(ranks(D[:, 0]), ranks(D[:, 1]))[0, 1]; r2 = np.corrcoef(ranks(D[:, 0]), ranks(D[:, 2]))[0, 1]
    print(f"({s},{t}) n={n}: Spearman(L1, log|Aut|) = {r1:+.3f}, Spearman(L1, liczba orbit) = {r2:+.3f}, grafów {len(D)}")
    # średni L1 w zależności od |Aut|
    for a in sorted(set(D[:, 1]))[:12]:
        m = D[:, 1] == a; print(f"   |Aut| = 2^{a:.2f}: grafów {int(m.sum())}, L1 średnio {D[m,0].mean():.2f}, udział L1=0 {(D[m,0]==0).mean():.3f}")
