# Claude, 29.12.2026: audyt sygnału „entropia wskazuje R(5,5) = 44–45”.
# Ta sama metoda co w sklejenie.py (krzywa s_k(x), x = d/(R-1), wielomian st. 3 na warstwach (3,4),(3,5),(3,6),(4,4))
# stosowana na ślepo do brzegów rodzin o ZNANYM R, których nie było w nauce: (3,7), (3,8), (3,9), (4,5).
# Jeśli metoda zawyża R dla znanych szkieł, sygnał dla (5,5) jest błędem metody, a nie informacją.
import numpy as np
exec(open('research/claude/licz_c/licz_c.py').read().split('print(f"warstw do nauki')[0])
for r in rows: r['x'] = r['d'] / (R[r['fam']] - 1)
TEST = {'(3,7)': (22, 23, 0.0318, 1229 / 191 / 231, 'szkło'), '(3,8)': (27, 28, 0.0537, 3251158 / 477142 / 351, 'szkło'),
        '(3,9)': (35, 36, -0.0130, 0.0, 'kryształ'), '(4,5)': (24, 25, 0.0667, 3137403 / 352366 / 276, 'szkło'),
        '(5,5)*': (42, None, 0.0105, 2040 / 328 / 861, 'szkło')}
FAZA = {'34': 'pośredni', '35': 'kryształ', '36': 'pośredni', '44': 'kryształ'}
def odwroc(feat, n, val):
    p = np.polyfit([r['x'] for r in rows], [r[feat] for r in rows], 3)
    best = min(range(n + 1, n + 8), key=lambda RR: abs(np.polyval(p, (RR - 1 - n) / (RR - 1)) - val))
    return best, {RR: round(float(np.polyval(p, (RR - 1 - n) / (RR - 1))), 4) for RR in range(n + 1, n + 5)}
print("A. Odwrócenie krzywej na ślepo (ta sama metoda co dla (5,5)):")
for nm, (n, Rt, sk, soft, f) in TEST.items():
    a, ka = odwroc('sk', n, sk); b, kb = odwroc('soft', n, soft)
    print(f"  {nm} n={n} ({f}): prawdziwe R = {Rt}; z entropii R = {a}; z miękkich krawędzi R = {b}")
print("B. Nauka krzywej: wartość na brzegu (x = 0) wg fazy brzegu")
for fam in R: print(f"  ({fam[0]},{fam[1]}) {FAZA[fam]}: s_k(R-1) = {[r['sk'] for r in rows if r['fam'] == fam and r['d'] == 0][0]:+.4f}")
print("  brzegi spoza nauki: (3,7) +0.0318, (3,8) +0.0537, (4,5) +0.0667 (szkła), (3,9) -0.0130 (kryształ); (5,5,42)* +0.0105")
print("C. Niepełność katalogu (5,5,42): k razy więcej klas podnosi s_k o log2(k)/861:")
for k in (1, 2, 10, 100, 1000): print(f"  k = {k}: s_k = {0.0105 + np.log2(k) / 861:.4f}")
