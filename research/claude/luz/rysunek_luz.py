# Claude, 29.12.2026: wykres luzu z wyników Actions (wyniki/luz_actions.txt, przebieg 52602132993).
import re, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
T = open('wyniki/luz_actions.txt').read()
rows = []
for m in re.finditer(r'\((\d),(\d+)\) n=(\d+) grafów (\d+): L1 średnio ([\d.]+) \(([\d.]+)% .*?C4 \(wymiana w pętli\) średnio ([\d.]+).*?usunięcie 1 wierzchołka: L1 średnio ([\d.]+)', T, re.S):
    s, t, n, g, l1, pr, c4, d1 = m.groups(); rows.append((int(s), int(t), int(n), float(l1), float(pr), float(c4), float(d1)))
R = {(3, 4): 9, (3, 5): 14, (3, 6): 18, (3, 7): 23, (3, 8): 28, (3, 9): 36, (4, 4): 18, (4, 5): 25, (4, 6): 36, (5, 5): 43}
rows = [r for r in rows if r[2] == R[(r[0], r[1])] - 1]; rows.sort(key=lambda r: r[2])
kr = {(3, 5), (3, 9), (4, 4)}
fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 5))
lab = [f'({r[0]},{r[1]})\nn={r[2]}' for r in rows]
a1.bar(range(len(rows)), [r[3] for r in rows], color=['#f47230' if (r[0], r[1]) in kr else '#257de0' for r in rows])
for i, r in enumerate(rows): a1.text(i, r[3] + 0.2, f'{r[4]:.2f}%', ha='center', fontsize=8, color='#191919')
a1.set_xticks(range(len(rows))); a1.set_xticklabels(lab, fontsize=8)
a1.set_ylabel('L1 = średnia liczba krawędzi miękkich'); a1.set_title('Luz przy n = R−1 (pomarańczowe: kryształy, luz 0; nad słupkiem: % krawędzi)', fontsize=10)
a2.plot([40, 41, 42], [16.910, 11.432, 6.220], 'o-', color='#257de0', lw=2, ms=8, label='(5,5): podgrafy znanych grafów 42')
a2.plot([42, 43], [6.220, 6.220 - 5.21], ':', color='#666666', lw=2)
a2.text(42.05, 3.2, 'prosta ekstrapolacja ≈ 1\n(nie dowód)', fontsize=9, color='#191919')
a2.set_xticks([40, 41, 42, 43]); a2.set_xlabel('liczba wierzchołków'); a2.set_ylabel('średnie L1')
a2.set_title('Utrata luzu: 16,91 → 11,43 → 6,22 (Lean: L1(G_{n+1}) ≤ L1(G_n) + n)', fontsize=10); a2.legend(frameon=False, fontsize=9)
for a in (a1, a2):
    a.grid(alpha=0.25, axis='y')
    for sp in ('top', 'right'): a.spines[sp].set_visible(False)
plt.tight_layout(); plt.savefig('wyniki/luz.png', dpi=140)
print(rows)
