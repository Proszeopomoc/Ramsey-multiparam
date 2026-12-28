# Claude, 28.12.2026: parametr porządku "kryształ czy szkło" dla wszystkich znanych brzegów R(s,t)-1.
# Dla każdego grafu brzegowego: |Aut| i liczba orbit wierzchołków (1 orbita = przechodni wierzchołkowo = kryształ).
import sys, gzip, math, statistics, pynauty
def g6adj(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    adj = {i: [] for i in range(n)}; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: adj[i].append(j); adj[j].append(i)
            k += 1
    return n, adj
D = sys.argv[1]
print("rodzina | R | n | grafów | przechodnie wierzch. | |Aut|=1 | max|Aut| | śr. log2|Aut| | min orbit | mediana orbit")
for nm, R, f in [('(3,3)', 6, None), ('(3,4)', 9, 'r34_8.g6'), ('(3,5)', 14, 'r35_13.g6'), ('(3,6)', 18, 'r36_17.g6'),
                 ('(3,7)', 23, 'r37_22.g6'), ('(3,8)', 28, 'r38_27.g6.gz'), ('(3,9)', 36, 'r39_35.g6'),
                 ('(4,4)', 18, 'r44_17.g6'), ('(4,5)', 25, 'r45_24.g6.gz'),
                 ('(4,6)*', '36-40', 'r46_35some.g6'), ('(5,5)*', '43-46', 'r55_42some.g6')]:
    if f is None:
        print(f"{nm} | {R} | 5 | 1 | 100.0% | 0.0% | 10 | 3.32 | 1 | 1   (C5, Paley P5)"); continue
    op = gzip.open if f.endswith('.gz') else open
    G = vt = triv = 0; mx = 0; lg = []; orb = []; n = 0
    with op(D + '/' + f, 'rt') as fh:
        for line in fh:
            line = line.strip()
            if not line: continue
            n, adj = g6adj(line); G += 1
            _, g1, g2, _, no = pynauty.autgrp(pynauty.Graph(n, adjacency_dict=adj))
            a = round(g1 * 10 ** g2); mx = max(mx, a); lg.append(math.log2(a)); orb.append(no)
            vt += (no == 1); triv += (a == 1)
    print(f"{nm} | {R} | {n} | {G} | {100*vt/G:.1f}% | {100*triv/G:.1f}% | {mx} | {statistics.mean(lg):.2f} | {min(orb)} | {statistics.median(orb)}")
print("* katalog częściowy (znane grafy), nie pełny; dla (5,5) 328 klas, dopełnienia mają te same grupy.")
