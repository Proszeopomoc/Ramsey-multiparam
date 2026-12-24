# Autor: Claude, 24.12.2026. Cechy kolorowań: typowe (populacja SMC) wobec przedłużalnych (podgrafy znanych grafów końcowych).
# Użycie (z katalogu krzywa-przezycia): python3 cechy.py plik_A plik_B ile [s t]
import sys, random, numpy as np, statistics as st
from pynauty import Graph, autgrp
def dec(g):
    n = ord(g[0]) - 63; bits = ''.join(format(ord(c) - 63, '06b') for c in g[1:]); A = np.zeros((n, n), int); k = 0
    for j in range(1, n):
        for i in range(j): A[i, j] = A[j, i] = int(bits[k]); k += 1
    return A
def k4(A):
    n = len(A); tot = 0
    for i in range(n):
        for j in range(i + 1, n):
            if A[i, j]:
                S = A[i] & A[j]; tot += S @ A @ S // 2
    return tot // 6
def cechy(A):
    n = len(A); B = 1 - A - np.eye(n, dtype=int); d = A.sum(1); ev = np.linalg.eigvalsh(A)
    tri_r = np.trace(A @ A @ A) // 6; tri_b = np.trace(B @ B @ B) // 6
    aut = round(autgrp(Graph(n, adjacency_dict={v: list(np.nonzero(A[v])[0]) for v in range(n)}))[1])
    return {"gestosc": float(A.sum() / (n * (n - 1))), "odch_stopni": float(d.std()), "trojkaty_mono": int(tri_r + tri_b),
            "K4_mono": int(k4(A) + k4(B)), "lambda_max": float(ev[-1]), "lambda_min": float(ev[0]), "Aut>1": aut > 1}
fa, fb, ile = sys.argv[1], sys.argv[2], int(sys.argv[3])
random.seed(2)
def wczytaj(f):
    L = list(dict.fromkeys(l.split()[0] for l in open(f) if l.strip()))   # bez duplikatów (kopie w populacji)
    random.shuffle(L); return L[:ile]
res = {}
for nazwa, f in (("typowe", fa), ("przedluzalne", fb)):
    G = wczytaj(f); C = [cechy(dec(g)) for g in G]
    res[nazwa] = {k: [c[k] for c in C] for k in C[0]}; res[nazwa]["_ile"] = len(G)
print(f"{'cecha':16s} {'typowe':>22s} {'przedłużalne':>22s}")
for k in res["typowe"]:
    if k == "_ile": continue
    a, b = res["typowe"][k], res["przedluzalne"][k]
    if k == "Aut>1": print(f"{k:16s} {100*sum(a)/len(a):21.1f}% {100*sum(b)/len(b):21.1f}%"); continue
    print(f"{k:16s} {st.mean(a):12.3f} ± {st.pstdev(a):7.3f} {st.mean(b):12.3f} ± {st.pstdev(b):7.3f}")
print("próbek:", res["typowe"]["_ile"], res["przedluzalne"]["_ile"])
