#!/usr/bin/env python3
"""Claude, 1.01.2027: domkniętość znanych (5,5,42) na przebudowy jednego wierzchołka.

Dla każdego grafu G (328 z dokładnością do dopełnienia) i każdego wierzchołka v wyliczamy WSZYSTKIE dobre profile X
(X ⊆ V − v bez czerwonej K4 z G − v, dopełnienie bez niebieskiej K4 — wskaźnik I_{G−v}(X) = 1), budujemy graf z v
o czerwonym sąsiedztwie X i wypisujemy go w g6 (stdout), razem z opisem (stderr): nr grafu, v, odległość |X Δ A_v|,
liczba zmienionych krawędzi, przyrost jednobarwnych trójkątów przy v.  Izomorfizm sprawdza osobno `labelg` (nauty).
Liczba trójkątów przez wierzchołek v o czerwonym sąsiedztwie X: t(v) = e_R(X) + e_B(V − v − X)   (dokładnie).
"""
import sys, itertools
from pysat.solvers import Cadical153

def g6(line):
    line = line.strip(); n = ord(line[0]) - 63; bits = []
    for ch in line[1:]:
        v = ord(ch) - 63; bits.extend((v >> (5 - k)) & 1 for k in range(6))
    M = [[0] * n for _ in range(n)]; t = 0
    for j in range(1, n):
        for i in range(j):
            if bits[t]: M[i][j] = M[j][i] = 1
            t += 1
    return n, M

def do_g6(n, M):
    bits = [M[i][j] for j in range(1, n) for i in range(j)]
    while len(bits) % 6: bits.append(0)
    return chr(n + 63) + ''.join(chr(63 + int(''.join(map(str, bits[k:k + 6])), 2)) for k in range(0, len(bits), 6))

def trojkaty_przez(n, M, v):
    U = [u for u in range(n) if u != v]
    X = [u for u in U if M[v][u]]; Y = [u for u in U if not M[v][u]]
    return (sum(1 for a, b in itertools.combinations(X, 2) if M[a][b]) +
            sum(1 for a, b in itertools.combinations(Y, 2) if not M[a][b]))

LIMIT = 100000
out = sys.stdout; log = sys.stderr
razem = 0; zbyt_wiele = 0
for nr, line in enumerate(open(sys.argv[1])):
    if not line.strip(): continue
    n, M = g6(line)
    for v in range(n):
        U = [u for u in range(n) if u != v]; idx = {u: i + 1 for i, u in enumerate(U)}
        cl = []
        for q in itertools.combinations(U, 4):
            s = [M[a][b] for a, b in itertools.combinations(q, 2)]
            if all(s): cl.append([-idx[t] for t in q])
            elif not any(s): cl.append([idx[t] for t in q])
        A = [1 if M[v][u] else 0 for u in U]
        t0 = trojkaty_przez(n, M, v)
        k = 0
        with Cadical153(bootstrap_with=cl) as s:
            s.add_clause([(-idx[u] if A[i] else idx[u]) for i, u in enumerate(U)])   # X ≠ A_v
            while s.solve():
                m = s.get_model(); X = [1 if m[idx[u] - 1] > 0 else 0 for u in U]
                M2 = [r[:] for r in M]
                for i, u in enumerate(U): M2[v][u] = M2[u][v] = X[i]
                d = sum(1 for i in range(len(U)) if X[i] != A[i])
                out.write(do_g6(n, M2) + '\n')
                log.write(f"{nr} {v} {d} {trojkaty_przez(n, M2, v) - t0}\n")
                razem += 1; k += 1
                s.add_clause([(-idx[u] if X[i] else idx[u]) for i, u in enumerate(U)])
                if k >= LIMIT: zbyt_wiele += 1; break
log.write(f"# przebudów razem: {razem}; wierzchołków z limitem: {zbyt_wiele}\n")
