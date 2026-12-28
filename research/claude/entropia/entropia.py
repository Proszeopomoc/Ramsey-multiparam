# Entropia resztkowa (Claude, 28.12.2026): dokładna liczba dobrych kolorowań K_n z etykietami,
# N(n) = Σ_G n!/|Aut(G)| po katalogu klas izomorfizmu (pełne katalogi McKaya), oraz entropia na krawędź
# s(n) = log2 N(n) / C(n,2) (1 bit = brak więzów, 0 = jedno kolorowanie). Kontrola: przegląd wszystkich 2^C(n,2)
# kolorowań dla małych n.
import sys, gzip, math, itertools, pynauty
def g6adj(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    adj = {i: [] for i in range(n)}; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: adj[i].append(j); adj[j].append(i)
            k += 1
    return n, adj
def count(path):
    op = gzip.open if path.endswith('.gz') else open
    tot = 0; G = 0; n = None
    with op(path, 'rt') as f:
        for line in f:
            line = line.strip()
            if not line: continue
            n, adj = g6adj(line); G += 1
            if n == 0: tot += 1; continue
            g = pynauty.Graph(n, adjacency_dict=adj)
            _, g1, g2, _, _ = pynauty.autgrp(g)
            aut = round(g1 * 10 ** g2)
            tot += math.factorial(n) // aut
    return n, G, tot
def brute(n, s, t):
    E = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(E)}
    S = [[idx[p] for p in itertools.combinations(q, 2)] for q in itertools.combinations(range(n), s)]
    T = [[idx[p] for p in itertools.combinations(q, 2)] for q in itertools.combinations(range(n), t)]
    c = 0
    for m in range(1 << len(E)):
        if any(all(m >> i & 1 for i in q) for q in S): continue
        if any(not any(m >> i & 1 for i in q) for q in T): continue
        c += 1
    return c
M = sys.argv[1]
for (s, t, R, nmax) in [(3, 4, 9, 8), (3, 5, 14, 13), (3, 6, 18, 17), (4, 4, 18, 17)]:
    print(f"== ({s},{t}), R = {R}")
    for n in range(3, nmax + 1):
        f = f"{M}/r{s}{t}_{n}.g6"
        import os
        if not os.path.exists(f): f += ".gz"
        nn, G, N = count(f)
        m = n * (n - 1) // 2
        ent = math.log2(N) / m
        kontrola = ""
        if m <= 21:
            b = brute(n, s, t); kontrola = f", przegląd wszystkich: {b} ({'zgodne' if b == N else 'NIEZGODNE'})"
        sk = (math.log2(N) - math.log2(math.factorial(n))) / m
        print(f"({s},{t}) n={n}: klas {G}, kolorowań z etykietami N = {N}, entropia na krawędź {ent:.4f} bit, "
              f"konfiguracyjna {sk:+.3f} bit, do brzegu R-1-n = {R-1-n}{kontrola}")
# (dopisane) entropia konfiguracyjna: odejmujemy n! przenumerowań, s_k(n) = log2(N/n!) / C(n,2);
# s_k < 0 oznacza, że dobrych kolorowań jest mniej niż przenumerowań jednego grafu (symetria, „kryształ”).
