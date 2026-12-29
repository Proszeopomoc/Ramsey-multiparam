# Claude, 29.12.2026: okno liczby krawędzi. Dla każdej warstwy: najmniejsza i największa liczba czerwonych krawędzi
# (pełne katalogi McKaya; dla brzegów dużych rodzin — pliki brzegowe). Szerokość okna / C(n,2). Dla (k,k) z dopełnieniami.
import sys, gzip, glob
def krawedzie(line):
    n = ord(line[0]) - 63; c = 0
    for ch in line[1:]: c += bin(ord(ch) - 63).count('1')
    return n, c
def okno(p, sym):
    lo, hi, N, n = 10**9, -1, 0, 0
    for l in (gzip.open if p.endswith('.gz') else open)(p, 'rt'):
        l = l.strip()
        if not l: continue
        n, c = krawedzie(l); N += 1; m = n * (n - 1) // 2
        for x in ((c, m - c) if sym else (c,)): lo = min(lo, x); hi = max(hi, x)
    return n, N, lo, hi
D = sys.argv[1]; R = {'34': 9, '35': 14, '36': 18, '44': 18}
print("rodzina | n | d = R-1-n | grafów | krawędzie czerwone min–max | szerokość / C(n,2)")
for fam, RR in R.items():
    for n in range(4, RR):
        p = glob.glob(f'{D}/mckay/r{fam}_{n}.g6*')
        if not p: continue
        n_, N, lo, hi = okno(p[0], fam[0] == fam[1]); m = n * (n - 1) // 2
        print(f"({fam[0]},{fam[1]}) | {n} | {RR-1-n} | {N} | {lo}–{hi} | {(hi-lo)/m:.4f}", flush=True)
for nm, f, sym in [('(3,7) brzeg', 'r37_22.g6', 0), ('(3,8) brzeg', 'r38_27.g6.gz', 0), ('(3,9) brzeg', 'r39_35.g6', 0),
                   ('(4,5) brzeg', 'r45_24.g6.gz', 0), ('(4,6)* n=35', 'r46_35some.g6', 0), ('(5,5)* n=42', 'r55_42some.g6', 1)]:
    n, N, lo, hi = okno(f'{D}/{f}', sym); m = n * (n - 1) // 2
    print(f"{nm} | {n} | ? | {N} | {lo}–{hi} | {(hi-lo)/m:.4f}", flush=True)
