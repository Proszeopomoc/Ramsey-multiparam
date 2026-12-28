# Claude, 28.12.2026: hipoteza "kryształ + jeden defekt": czy usunięcie jednego wierzchołka z grafu brzegowego (n = R-1)
# daje graf przechodni wierzchołkowo (kryształ) na n-1 wierzchołkach? Liczymy dla każdej rodziny:
# ile grafów brzegowych ma choć jeden taki wierzchołek i ile jest takich wierzchołków.
import sys, gzip, pynauty
def g6adj(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    adj = {i: set() for i in range(n)}; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: adj[i].add(j); adj[j].add(i)
            k += 1
    return n, adj
def vt(n, adj):
    return pynauty.autgrp(pynauty.Graph(n, adjacency_dict={v: list(a) for v, a in adj.items()}))[4] == 1
D = sys.argv[1]
for nm, f in [('(3,4)', 'r34_8.g6'), ('(3,5)', 'r35_13.g6'), ('(3,6)', 'r36_17.g6'), ('(3,7)', 'r37_22.g6'),
              ('(3,8)', 'r38_27.g6.gz'), ('(3,9)', 'r39_35.g6'), ('(4,4)', 'r44_17.g6'), ('(4,5)', 'r45_24.g6.gz'),
              ('(4,6)*', 'r46_35some.g6'), ('(5,5)*', 'r55_42some.g6')]:
    op = gzip.open if f.endswith('.gz') else open
    G = zG = zV = 0
    with op(D + '/' + f, 'rt') as fh:
        for line in fh:
            line = line.strip()
            if not line: continue
            n, adj = g6adj(line); G += 1; ile = 0
            for v in range(n):
                m = [u for u in range(n) if u != v]; ix = {u: i for i, u in enumerate(m)}
                sub = {ix[u]: {ix[w] for w in adj[u] if w != v} for u in m}
                ile += vt(n - 1, sub)
            zG += ile > 0; zV += ile
    print(f"{nm} n={n}: grafów {G}; z defektem (G-v kryształ) {zG} = {100*zG/G:.2f}%; takich wierzchołków łącznie {zV}", flush=True)
print("* katalog częściowy")
