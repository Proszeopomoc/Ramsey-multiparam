# Entropia konfiguracyjna na warstwie brzegowej (Claude, 28.12.2026):
# s_k = log2( Σ_G 1/|Aut(G)| ) / C(n,2) po katalogu warstwy n (dla (5,5,42) katalog 328 klas z dopełnieniami = 656).
# Porównanie: warstwa n = R−1 (ostatnia z rozwiązaniami) i warstwy niżej, dla rodzin o znanym R.
import sys, gzip, math, pynauty
def g6adj(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    adj = {i: [] for i in range(n)}; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: adj[i].append(j); adj[j].append(i)
            k += 1
    return n, adj
def sk(path, z_dopelnieniem=False):
    op = gzip.open if path.endswith('.gz') else open
    tot = 0.0; G = 0
    with op(path, 'rt') as f:
        for line in f:
            line = line.strip()
            if not line: continue
            n, adj = g6adj(line); G += 1
            _, g1, g2, _, _ = pynauty.autgrp(pynauty.Graph(n, adjacency_dict=adj))
            tot += 1.0 / round(g1 * 10 ** g2)
    if z_dopelnieniem: tot *= 2; G *= 2
    return n, G, math.log2(tot) / (n * (n - 1) // 2)
D = sys.argv[1]
for nm, f, dop in [('(3,4) R-1=8', 'r34_8.g6', 0), ('(3,5) R-1=13', 'r35_13.g6', 0), ('(3,6) R-1=17', 'r36_17.g6', 0),
                   ('(3,7) R-1=22', 'r37_22.g6', 0), ('(3,8) R-1=27', 'r38_27.g6.gz', 0), ('(3,9) R-1=35', 'r39_35.g6', 0),
                   ('(4,4) R-1=17', 'r44_17.g6', 0), ('(4,5) R-1=24', 'r45_24.g6.gz', 0),
                   ('(5,5) n=42, katalog 656', 'r55_42some.g6', 1)]:
    n, G, s = sk(D + '/' + f, dop)
    print(f"{nm}: grafów {G}, entropia konfiguracyjna {s:+.4f} bit na krawędź")
