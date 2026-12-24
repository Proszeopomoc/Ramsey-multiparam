# Autor: Claude, 24.12.2026. Zestawienie przebiegów populacja.c (P = 100 000, 6 ziaren na rodzinę):
# średnia N(n) z ziaren, rozrzut, porównanie z wartościami dokładnymi, współczynnik przeżycia
# lambda(n) = N(n+1) / (N(n) * 2^n) i „punkt wymarcia” populacji wobec końca rodziny.
import glob, math, json, statistics as st
dok = {(5, 5): {4: 64, 5: 1022, 6: 32424, 7: 2028536, 8: 247728234, 9: 58295361278},
       (4, 4): {4: 62, 5: 892, 6: 22484, 7: 923012, 8: 55881692}}
k = json.load(open('konce.json'))
dok[(4, 4)].update({16: int(k['4,4,16']), 17: int(k['4,4,17'])})
dok[(3, 7)] = {22: int(k['3,7,22'])}
koniec = {(4, 4): 17, (3, 7): 22, (5, 5): '42 (hipoteza)'}
out = {}
for (s, t) in ((4, 4), (3, 7), (5, 5)):
    runs = []
    for f in sorted(glob.glob(f'wyniki/p100k_{s}{t}_s*.txt')):
        d = {}
        for l in open(f):
            if l.startswith('#'): continue
            p = l.split(); d[int(p[0])] = float(p[2]) if p[2] not in ('inf', '-inf') else 0.0
        runs.append(d)
    ns = sorted(runs[0]); print(f"\n({s},{t})  koniec rodziny: {koniec[(s, t)]}")
    print(" n   średnia N(n)    rozrzut ziaren   dokładnie        lambda(n-1)")
    prev = None; tab = []
    for n in ns:
        vals = [r.get(n, 0.0) for r in runs]
        if n < 4 or max(vals) == 0 and (prev is None or prev == 0): prev = 0 if max(vals) == 0 else st.mean(vals); continue
        m = st.mean(vals); sd = st.pstdev(vals) / m if m else 0
        lam = m / (prev * 2 ** (n - 1)) if prev else float('nan')
        ex = dok[(s, t)].get(n)
        print(f"{n:2d}  {m:12.4e}   {100*sd:6.1f}%        {('%.4e' % ex) if ex else '':12s}   {lam:.3e}")
        tab.append({"n": n, "srednia": m, "rozrzut_proc": 100 * sd, "dokladnie": ex, "lambda": lam})
        prev = m
    zgas = [max([n for n in r if r[n] > 0]) for r in runs]
    print("ostatnie n z żywą populacją (6 ziaren):", zgas)
    out[f"{s},{t}"] = {"tabela": tab, "wymarcie": zgas}
json.dump(out, open('wyniki/zestawienie.json', 'w'), indent=1)
