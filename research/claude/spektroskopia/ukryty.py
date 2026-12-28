# Claude, 29.12.2026: ukryty porządek "jak w nadprzewodniku": symetria cechowania = przełączanie Seidla.
# Dla grafu G: |Aut(G)|; |Aut(dwugrafu)| = |Aut(D(G))|/2, D = podwójne nakrycie Seidla (v+,v-; v+w+, v-w- gdy vw∈E;
# v+w-, v-w+ gdy vw∉E); liczba różnych wartości własnych macierzy Seidla S = J - I - 2A (niezmiennik przełączania);
# odbicie: G ≅ dopełnienie? oraz dwugraf(G) ≅ dwugraf(dopełnienia)? (D(G) ≅ D(Ḡ)). Kontrola: losowe o tych samych stopniach.
import sys, gzip, random, numpy as np, networkx as nx, pynauty
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n), dtype=int); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def png(A):
    n = len(A); return pynauty.Graph(n, adjacency_dict={i: [j for j in range(n) if A[i, j]] for i in range(n)})
def aut(A): _, g1, g2, _, _ = pynauty.autgrp(png(A)); return round(g1 * 10 ** g2)
def D(A):
    n = len(A); B = np.zeros((2 * n, 2 * n), dtype=int)
    for i in range(n):
        for j in range(n):
            if i == j: continue
            if A[i, j]: B[i, j] = B[n + i, n + j] = 1
            else: B[i, n + j] = B[n + i, j] = 1
    return B
def dop(A): n = len(A); return 1 - A - np.eye(n, dtype=int)
def cert(A): return pynauty.certificate(png(A))
def miary(A):
    n = len(A); S = np.ones((n, n)) - np.eye(n) - 2 * A
    sw = len(np.unique(np.round(np.linalg.eigvalsh(S), 6))) / n
    a = aut(A); t = aut(D(A)) // 2
    samo = cert(A) == cert(dop(A)); samoD = cert(D(A)) == cert(D(dop(A)))
    return a, t, sw, samo, samoD
def losowy(A, rng):
    G = nx.from_numpy_array(A); m = G.number_of_edges()
    try: nx.double_edge_swap(G, nswap=4 * m, max_tries=100 * m, seed=rng.randrange(10**9))
    except Exception: pass
    return nx.to_numpy_array(G, nodelist=range(len(A)), dtype=int)
Dd = sys.argv[1]; rng = random.Random(2)
print("rodzina | grafów | śr.log2|Aut G| | śr.log2|Aut dwugrafu| | dwugraf większy | Seidel różne/n | G≅dopełn. | dwugraf≅odbicie || kontrola: log2 dwugrafu | Seidel różne/n | dwugraf≅odbicie")
for nm, f in [('(3,4)', 'r34_8.g6'), ('(3,5)', 'r35_13.g6'), ('(3,6)', 'r36_17.g6'), ('(3,7)', 'r37_22.g6'),
              ('(3,8)', 'r38_27.g6.gz'), ('(3,9)', 'r39_35.g6'), ('(4,4)', 'r44_17.g6'), ('(4,5)', 'r45_24.g6.gz'),
              ('(4,6)*', 'r46_35some.g6'), ('(5,5)*', 'r55_42some.g6')]:
    L = [l.strip() for l in (gzip.open if f.endswith('.gz') else open)(Dd + '/' + f, 'rt') if l.strip()]
    if len(L) > 1500: L = rng.sample(L, 1500)
    M = [miary(g6(l)) for l in L]; K = [miary(losowy(g6(l), rng)) for l in L[:300]]
    lg = lambda x: float(np.mean([np.log2(v) for v in x]))
    print(f"{nm} | {len(L)} | {lg([m[0] for m in M]):.2f} | {lg([m[1] for m in M]):.2f} | {100*np.mean([m[1] > m[0] for m in M]):.1f}% | "
          f"{np.mean([m[2] for m in M]):.3f} | {100*np.mean([m[3] for m in M]):.1f}% | {100*np.mean([m[4] for m in M]):.1f}% || "
          f"{lg([k[1] for k in K]):.2f} | {np.mean([k[2] for k in K]):.3f} | {100*np.mean([k[4] for k in K]):.1f}%", flush=True)
print("* katalog częściowy; próbki: do 1500 grafów, kontrola do 300.")
