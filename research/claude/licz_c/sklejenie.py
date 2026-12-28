# Sklejenie danych (Claude i M. Machura, 28.12.2026): czy cechy warstw wszystkich rodzin leżą na jednej krzywej
# po przeskalowaniu odległości od brzegu? Zmienne: d (warstwy), x = d/(R-1) (ułamek drogi), u = d/w(n) (część luzu).
# Miara: jedna krzywa (wielomian st. 3) dopasowana do 3 rodzin przewiduje cechę 4. rodziny; średni błąd.
import re, numpy as np
exec(open('research/claude/licz_c/licz_c.py').read().split('print(f"warstw do nauki')[0])
T = dict(sk=0.0105, soft=2040 / 328 / 861, izol=0.0, najw=0.39, w=7)
for r in rows: r['x'] = r['d'] / (R[r['fam']] - 1); r['u'] = r['d'] / r['w'] if r['w'] else 0
def blad(var, feat, deg=3):
    e = []
    for fam in R:
        tr = [r for r in rows if r['fam'] != fam]; te = [r for r in rows if r['fam'] == fam]
        p = np.polyfit([r[var] for r in tr], [r[feat] for r in tr], deg)
        e += [abs(np.polyval(p, r[var]) - r[feat]) for r in te]
    return np.mean(e)
print("cecha | zmienna: d | x = d/(R-1) | u = d/w   (średni błąd przewidywania cechy dla nowej rodziny)")
for feat in ['soft', 'sk']:
    print(f"{feat:5s} | " + " | ".join(f"{blad(v, feat):.4f}" for v in ['d', 'x', 'u']))
# odwrócenie dla (5,5,42) przy najlepszej zmiennej: dla R = 43..46 policz x, u i porównaj z krzywą
for var in ['x', 'u']:
    for feat in ['soft', 'sk']:
        p = np.polyfit([r[var] for r in rows], [r[feat] for r in rows], 3)
        out = []
        for RR in (43, 44, 45, 46):
            d = RR - 1 - 42; v = d / (RR - 1) if var == 'x' else d / 7
            out.append(f"R={RR}: krzywa {np.polyval(p, v):.4f}")
        print(f"{var}, {feat}: (5,5,42) ma {T[feat]:.4f}; " + "; ".join(out))
