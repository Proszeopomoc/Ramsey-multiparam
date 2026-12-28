# Claude, 29.12.2026: statystyka poziomów <r> (Poisson 0.386, GOE 0.531) warstwa po warstwie, od brzegu R-1 w dół,
# z kontrolą: losowe grafy o tych samych stopniach. Pełne warstwy McKaya (data/mckay), próbka do 1500 na warstwę.
import sys, gzip, glob, os, random, numpy as np, networkx as nx
sys.path.insert(0, os.path.dirname(__file__)); from spektr import g6, losowy
def r(A):
    w = np.sort(np.linalg.eigvalsh(A))[:-1]; sp = np.diff(w); sp = sp[sp > 1e-6]
    return np.mean([min(a, b) / max(a, b) for a, b in zip(sp, sp[1:])]) if len(sp) > 2 else np.nan
rng = random.Random(3); R = {'34': 9, '35': 14, '36': 18, '44': 18}
print("rodzina | n | do brzegu R-1-n | grafów | <r> brzeg | <r> kontrola | różnica")
for k in ('35', '36', '44'):
    for n in range(R[k] - 1, R[k] - 7, -1):
        p = [f for f in glob.glob(f"{sys.argv[1]}/r{k}_{n}.g6*")]
        if not p: continue
        L = [l.strip() for l in (gzip.open if p[0].endswith('.gz') else open)(p[0], 'rt') if l.strip()]
        if len(L) > 1500: L = rng.sample(L, 1500)
        a = np.nanmean([r(g6(l)) for l in L]); b = np.nanmean([r(losowy(g6(l), rng)) for l in L[:500]])
        print(f"({k[0]},{k[1]}) | {n} | {R[k]-1-n} | {len(L)} | {a:.3f} | {b:.3f} | {a-b:+.3f}", flush=True)
