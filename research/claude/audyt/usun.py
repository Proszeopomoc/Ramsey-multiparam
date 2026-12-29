# Claude, 29.12.2026: krzywa sztywności atomów dla SZKIEŁ. Warstwy poniżej brzegu odtwarzane przez usuwanie k = 1, 2, 3
# losowych wierzchołków z grafów brzegowych (podgrafy dobrego kolorowania są dobre; próbka obciążona: tylko grafy
# rozszerzalne, ale tak samo dla wszystkich rodzin). d = (R-1) - n. Dla (5,5): d = D0 + k, D0 = R(5,5) - 43 nieznane.
# Dopasowanie D0: która wartość ustawia punkty (5,5) na krzywej szkieł (3,7),(3,8),(4,5) w zmiennej x = d/(R-1).
import sys, gzip, random, numpy as np
exec(open('research/claude/audyt/atomy.py').read().split('rng = random.Random(7)')[0])
rng = random.Random(8); D = sys.argv[1]
def prob(f, s, t, ile, kmax=3):
    L = [l.strip() for l in (gzip.open if f.endswith('.gz') else open)(f'{D}/{f}', 'rt') if l.strip()]
    if len(L) > ile: L = rng.sample(L, ile)
    out = {}
    for k in range(kmax + 1):
        v = []
        for l in L:
            A = g6(l); keep = sorted(rng.sample(range(len(A)), len(A) - k)); v.append(cecha(A[np.ix_(keep, keep)], s, t))
        out[k] = float(np.mean(v)); print(f"  ({s},{t}) usunięte {k}: n={len(A)-k}, sztywność {out[k]:.4f}", flush=True)
    return out
SZ = {'(3,7)': ('r37_22.g6', 3, 7, 23), '(3,8)': ('r38_27.g6.gz', 3, 8, 28), '(4,5)': ('r45_24.g6.gz', 4, 5, 25)}
pts = []
for nm, (f, s, t, R) in SZ.items():
    o = prob(f, s, t, 120)
    for k, v in o.items(): pts.append((k / (R - 1), v, nm))
o55 = prob('r55_42some.g6', 5, 5, 80)
print("Krzywe szkieł (x, sztywność):", [(round(x, 3), round(v, 3), nm) for x, v, nm in pts])
for zost in [None] + list(SZ):
    P = [(x, v) for x, v, nm in pts if nm != zost]
    p = np.polyfit([x for x, _ in P], [v for _, v in P], 2)
    if zost:   # test: ustal D0 dla pominiętego szkła (prawdziwe D0 = 0)
        f, s, t, R = SZ[zost]; own = {round(x * (R - 1)): v for x, v, nm in pts if nm == zost}
        err = {D0: np.mean([(np.polyval(p, (D0 + k) / (R - 1 + D0)) - own[k]) ** 2 for k in own]) for D0 in range(0, 5)}
        print(f"test zostaw-szkło {zost}: najlepsze D0 = {min(err, key=err.get)} (prawdziwe 0); błędy " + ", ".join(f"{d}:{e:.5f}" for d, e in err.items()))
    else:
        err = {D0: np.mean([(np.polyval(p, (D0 + k) / (42 + D0)) - o55[k]) ** 2 for k in o55]) for D0 in range(0, 5)}
        print(f"(5,5): błąd dopasowania dla R = 43 + D0: " + ", ".join(f"R={43+d}:{e:.5f}" for d, e in err.items()) + f"  → najlepsze R = {43 + min(err, key=err.get)}")
