# Wartościowości (Claude, 28.12.2026): czerwone stopnie w grafach brzegowych a okno stopni z lematu Greenwooda–Gleasona.
# Krawędź grafu w pliku g6 = kolor czerwony (zakazana czerwona K_s), brak krawędzi = niebieski (zakazana niebieska K_t).
# Okno przy n wierzchołkach: d ∈ [n-1-(b-1), a-1], a = R(s-1,t), b = R(s,t-1); luz w = a+b-1-n (przy n = R-1: w = ładunek).
import sys, gzip, collections, math
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    deg = [0]*n; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: deg[i] += 1; deg[j] += 1
            k += 1
    return n, deg
def run(name, path, a, b, compl=False):
    op = gzip.open if path.endswith('.gz') else open
    H = collections.Counter(); reg = 0; G = 0; seq = collections.Counter()
    with op(path, 'rt') as f:
        for line in f:
            line = line.strip()
            if not line: continue
            n, deg = g6(line); G += 1
            if compl: deg2 = [n - 1 - d for d in deg]
            for d in deg: H[d] += 1
            if compl:
                for d in deg2: H[d] += 1
            if len(set(deg)) == 1: reg += 1
            seq[len(set(deg))] += 1
    lo, hi = n - 1 - (b - 1), a - 1; w = a + b - 1 - n
    tot = sum(H.values()); ent = -sum(c/tot*math.log2(c/tot) for c in H.values())
    hist = ' '.join(f'{d}:{100*H[d]/tot:.1f}%' for d in sorted(H))
    print(f'{name}: n={n}, luz w={w}, okno [{lo},{hi}] ({hi-lo+1} wartości), grafów {G}, regularnych {reg} ({100*reg/G:.1f}%), '
          f'zajęte stopnie {min(H)}–{max(H)}, entropia stopni {ent:.2f} bit; rozkład {hist}')
D = sys.argv[1]
run('(5,2)=(2,5) n=4', None, 0, 0) if False else None
run('(3,3) n=5 [C5]', D + '/mckay/r34_5.g6', 3, 3) if False else None
for nm, f, a, b, c in [('(3,4) n=8', 'r34_8.g6', 4, 6, 0), ('(3,5) n=13', 'r35_13.g6', 5, 9, 0), ('(3,6) n=17', 'r36_17.g6', 6, 14, 0),
                       ('(3,7) n=22', 'r37_22.g6', 7, 18, 0), ('(3,8) n=27', 'r38_27.g6.gz', 8, 23, 0), ('(3,9) n=35', 'r39_35.g6', 9, 28, 0),
                       ('(4,4) n=17', 'r44_17.g6', 9, 9, 0), ('(4,4) n=16', 'mckay/r44_16.g6', 9, 9, 0), ('(4,4) n=15', 'mckay/r44_15.g6', 9, 9, 0),
                       ('(4,5) n=24', 'r45_24.g6.gz', 14, 18, 0), ('(4,6) n=35 (niepełny)', 'r46_35some.g6', 18, 25, 0),
                       ('(5,5) n=42 (z dopełnieniami)', 'r55_42some.g6', 25, 25, 1)]:
    run(nm, D + '/' + f, a, b, bool(c))
