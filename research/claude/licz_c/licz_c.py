# Liczenie ładunku c(5,5) z cech warstw (Claude i M. Machura, 28.12.2026).
# Klucz: na warstwie n luz w(n) = R(s-1,t) + R(s,t-1) - 1 - n jest znany dokładnie, a odległość od brzegu d = (R-1) - n
# spełnia c = w(n) - d. Dla (5,5) przy n = 42: w = 7, więc c(5,5) = 7 - d.
# Uczymy się przewidywać d z cech warstwy na 4 rodzinach z pełnymi katalogami (wszystkie warstwy), sprawdzamy
# „zostaw jedną rodzinę” i stosujemy do (5,5,42). To jest dopasowanie funkcji do danych, nie dowód.
import re, math, itertools
E1 = 'research/claude/entropia/wyniki_52335859189.txt'; E2 = 'research/claude/skupiska/wyniki_52294989452.txt'
R = {'34': 9, '35': 14, '36': 18, '44': 18}
A = {'34': (4, 6), '35': (5, 9), '36': (6, 14), '44': (9, 9)}   # (R(s-1,t), R(s,t-1))
X = {}
for l in open(E1):
    m = re.match(r"\((\d),(\d)\) n=(\d+): .*konfiguracyjna ([+-][\d.]+)", l)
    if m: X[(m.group(1) + m.group(2), int(m.group(3)))] = {'sk': float(m.group(4))}
for l in open(E2):
    m = re.match(r"\((\d),(\d)\) n=(\d+): grafów (\d+), zmian jednej krawędzi (\d+).*izolowanych (\d+).*największe skupisko \d+ \(([\d.]+)%\)", l)
    if m:
        k = (m.group(1) + m.group(2), int(m.group(3)))
        if k in X:
            n = k[1]; G = int(m.group(4)); f = int(m.group(5))
            X[k].update(soft=f / G / (n * (n - 1) / 2), izol=int(m.group(6)) / G, najw=float(m.group(7)) / 100)
rows = []
for (fam, n), v in sorted(X.items()):
    if 'soft' not in v or n < 5: continue
    a, b = A[fam]; w = a + b - 1 - n; d = R[fam] - 1 - n
    rows.append(dict(fam=fam, n=n, w=w, d=d, **v))
print(f"warstw do nauki: {len(rows)} (rodziny (3,4) (3,5) (3,6) (4,4), n ≥ 5)")
T = dict(sk=0.0105, soft=2040 / 328 / 861, izol=0.0, najw=0.39, w=7)   # (5,5,42): pomiary z katalogu 656
print("(5,5,42):", {k: round(v, 4) for k, v in T.items()})
def fit(tr, feats):   # najmniejsze kwadraty d ~ 1 + cechy
    import numpy as np
    Xm = np.array([[1] + [r[f] for f in feats] for r in tr]); y = np.array([r['d'] for r in tr])
    b, *_ = np.linalg.lstsq(Xm, y, rcond=None); return b
def pred(b, r, feats): return b[0] + sum(bi * r[f] for bi, f in zip(b[1:], feats))
print("\nmodel (cechy) | błąd „zostaw rodzinę” (średni |Δd|) | przewidziane d dla (5,5,42) | c(5,5) = 7 − d | R(5,5) = 43 + d")
wyn = []
for k in range(1, 4):
    for feats in itertools.combinations(['sk', 'soft', 'izol', 'najw'], k):
        err = []
        for fam in R:
            tr = [r for r in rows if r['fam'] != fam]; te = [r for r in rows if r['fam'] == fam]
            b = fit(tr, feats); err += [abs(pred(b, r, feats) - r['d']) for r in te]
        b = fit(rows, feats); dd = pred(b, T, feats)
        wyn.append((sum(err) / len(err), feats, dd))
for e, feats, dd in sorted(wyn):
    print(f"{'+'.join(feats):18s} | {e:5.2f} | {dd:6.2f} | {7 - dd:6.2f} | {43 + dd:6.2f}")

# Test na danych spoza nauki: warstwy brzegowe (d = 0) rodzin (3,7), (3,8), (3,9), (4,5) (z wyników skupiska i entropii).
TEST = {'(3,7) n=22': dict(sk=0.0318, soft=1229 / 191 / 231, izol=4 / 191, najw=0.754),
        '(3,8) n=27': dict(sk=0.0537, soft=3251158 / 477142 / 351, izol=289 / 477142, najw=0.810),
        '(3,9) n=35': dict(sk=-0.0130, soft=0.0, izol=1.0, najw=1.0),
        '(4,5) n=24': dict(sk=0.0667, soft=3137403 / 352366 / 276, izol=104 / 352366, najw=0.254)}
print("\ntest na brzegach spoza nauki (prawdziwe d = 0): przewidziane d")
print("model              | " + " | ".join(TEST) + " | średni |d|")
for e, feats, dd in sorted(wyn)[:8]:
    b = fit(rows, feats); ps = [pred(b, v, feats) for v in TEST.values()]
    print(f"{'+'.join(feats):18s} | " + " | ".join(f"{p:8.2f}" for p in ps) + f" | {sum(map(abs, ps)) / len(ps):.2f}")
