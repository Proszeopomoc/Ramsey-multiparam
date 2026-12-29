# Claude, 29.12.2026: wykres hipotezy 15 z wyników Actions (wyniki/delta_actions.jsonl).
import json, collections, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
W = [json.loads(l) for l in open('wyniki/delta_actions.jsonl')]
kol = ['#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac', '#008a17', '#6a4ce2', '#ec4647']
fam = collections.OrderedDict()
for w in W: fam.setdefault((w['s'], w['t']), []).append(w)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 5.2))
for i, ((s, t), ws) in enumerate(fam.items()):
    c = kol[i]; Rr = ws[0]['R']; z = {}
    for w in ws: z.update({int(k): v for k, v in w['zapas'].items()})
    xs = sorted(k for k, v in z.items() if v is not None)
    a1.plot([x - Rr for x in xs], [z[x] for x in xs], '-', color=c, lw=2, label=f'({s},{t}) zapas tożsamości')
    for x in sorted(z):
        if z[x] is None and x <= Rr: a1.plot(x - Rr, 0, 'x', color=c, ms=10, mew=2)
    for w in ws:
        a1.plot(w['n'] - Rr, w['srednie_min'], 'o', color=c, ms=9, markeredgecolor='white', mew=2)
        a1.plot(w['n'] - Rr, w['min_delta'], 'v', color=c, ms=9, markerfacecolor='white', mew=2)
a1.axhline(0, color='#666666', lw=1); a1.set_xlabel('n − R (dla (5,5): R = 43 hipotetycznie)'); a1.set_ylabel('na wierzchołek')
a1.set_title('Zapas tożsamości (linia), średni brak δ (●), najmniejszy δ (▽); × = brak dozwolonych stopni', fontsize=10)
a1.legend(fontsize=9, frameon=False); a1.grid(alpha=0.25)
# panel 2: (5,5,42) — rozkład δ wierzchołków (z hipoteza15.py, te same dane)
d = {11: 48, 12: 208, 13: 913, 14: 2491, 15: 2834, 16: 2326, 17: 1992, 18: 1370, 19: 985, 20: 453, 21: 152, 22: 4}
a2.bar(list(d), list(d.values()), color='#257de0', width=0.8)
a2.axvline(17, color='#f47230', lw=2); a2.text(17.15, max(d.values()) * 0.95, 'zapas przy 42: 17', color='#191919', fontsize=9)
a2.axvline(14.5, color='#ec4647', lw=2, ls='--'); a2.text(10.6, max(d.values()) * 0.95, 'dopuszczalna średnia\nprzy 43: 14,5', color='#191919', fontsize=9)
a2.set_xlabel('brak δ(v) do maksimum krawędzi sąsiedztw'); a2.set_ylabel('liczba wierzchołków (328 grafów × 42)')
a2.set_title('(5,5,42): rozkład δ; średnie grafów 15,48–16,43, minimum 11', fontsize=10); a2.grid(alpha=0.25, axis='y')
for a in (a1, a2):
    for sp in ('top', 'right'): a.spines[sp].set_visible(False)
plt.tight_layout(); plt.savefig('wyniki/hipoteza15.png', dpi=140)
