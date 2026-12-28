# Wykresy do preprintu (Claude, 28.12.2026). Dane: wyniki workflowów w repo (gałąź claude/krzywa-przezycia):
# entropia/wyniki_52335859189.txt, walencje/wyniki_52329609148.txt, skupiska/wyniki_52294989452.txt,
# odtworz (funkcja podziału R(3,3)), przekatna (granice R(n,n) z przeglądu Radziszowskiego DS1).
# Użycie: python3 rysunki.py  ->  rys_*_pl.pdf, rys_*_en.pdf
import math
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
C = ['#257de0', '#f47230', '#00b894', '#f2a600']  # domyślna, zweryfikowana paleta (sloty 1-4)
TX, TX2, GRID = '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': TX2, 'axes.labelcolor': TX, 'xtick.color': TX2, 'ytick.color': TX2,
                     'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': GRID,
                     'grid.linewidth': 0.6, 'legend.frameon': False, 'pdf.fonttype': 42})
L = {
 'pl': dict(n='n', diag_y='log₂ R(n,n)', diag_t='Przekątna R(n,n): znane wartości i przedziały',
            es='granica Erdősa–Szekeresa log₂ C(2n−2, n−1)', er='dolna granica Erdősa n/2', znane='wartości i przedziały',
            d_y='przyrost log₂ (R(n,n)/R(n−1,n−1)) [bit]', d_t='Przyrosty na przekątnej',
            d_lo='średnio ≥ ½ (Erdős 1947)', d_hi='średnio ≤ log₂ 3,7992 ≈ 1,93',
            e_x='odległość od brzegu (R − 1) − n', e_y='entropia konfiguracyjna [bit na krawędź]',
            e_t='Entropia konfiguracyjna warstw', e55='(5,5), n = 42 (przy R = 43)',
            k_y='liczba skupisk', k_x='n', k_t='(4,4): skupiska rozwiązań (zmiany jednej krawędzi)', iz='w tym izolowane',
            m_t='Dlaczego krawędzie są zamrożone', m_x='udział krawędzi [%]', soft='miękkie', sat='nasycenie', fru='frustracja',
            z_t='R(3,3): najbliższe niezerowe zero Z_n(q)', z_y='|q| najbliższego zera ≠ 0', z0='zero w q = 0 (krotność)'),
 'en': dict(n='n', diag_y='log₂ R(n,n)', diag_t='Diagonal R(n,n): known values and intervals',
            es='Erdős–Szekeres bound log₂ C(2n−2, n−1)', er='Erdős lower bound n/2', znane='values and intervals',
            d_y='increment log₂ (R(n,n)/R(n−1,n−1)) [bit]', d_t='Increments along the diagonal',
            d_lo='average ≥ ½ (Erdős 1947)', d_hi='average ≤ log₂ 3.7992 ≈ 1.93',
            e_x='distance to the boundary (R − 1) − n', e_y='configurational entropy [bit per edge]',
            e_t='Configurational entropy of the layers', e55='(5,5), n = 42 (if R = 43)',
            k_y='number of clusters', k_x='n', k_t='(4,4): solution clusters (single-edge moves)', iz='of which isolated',
            m_t='Why edges are frozen', m_x='share of edges [%]', soft='soft', sat='saturation', fru='frustration',
            z_t='R(3,3): nearest non-zero zero of Z_n(q)', z_y='|q| of nearest zero ≠ 0', z0='zero at q = 0 (multiplicity)'),
}
D = {2: (2, 2), 3: (6, 6), 4: (18, 18), 5: (43, 46), 6: (102, 160), 7: (205, 492), 8: (282, 1518), 9: (565, 4956), 10: (798, 16064)}
SK = {'(3,4)': [(3, .074), (4, .123), (5, .142), (6, .131), (7, .069), (8, -.043)],
      '(3,5)': [(3, .074), (4, .129), (5, .169), (6, .198), (7, .214), (8, .217), (9, .202), (10, .167), (11, .108), (12, .025), (13, -.073)],
      '(3,6)': [(n, v) for n, v in zip(range(3, 18), [.074, .129, .169, .200, .225, .244, .257, .263, .262, .251, .230, .197, .152, .093, .014])],
      '(4,4)': [(n, v) for n, v in zip(range(3, 18), [.138, .228, .289, .331, .358, .373, .376, .367, .346, .310, .259, .187, .087, -.017, -.052])]}
RR = {'(3,4)': 9, '(3,5)': 14, '(3,6)': 18, '(4,4)': 18}
K44 = {n: (1, 0) for n in range(3, 12)}; K44.update({12: (2, 0), 13: (3, 1), 14: (2, 0), 15: (8, 2), 16: (2, 2), 17: (1, 1)})
MECH = [('(3,3) n=5', 0, 100, 0), ('(3,5) n=13', 0, 100, 0), ('(4,4) n=17', 0, 100, 0), ('(3,4) n=8', 13.10, 66.67, 20.24),
        ('(3,6) n=17', 2.73, 67.44, 29.83), ('(3,7) n=22', 2.79, 68.25, 28.97), ('(3,8) n=27', 1.94, 68.81, 29.25),
        ('(3,9) n=35', 0, 76.47, 23.53), ('(4,5) n=24', 3.23, 0.02, 96.75), ('(4,6) n=35', 0.70, 0, 99.30), ('(5,5) n=42', 0.72, 0, 99.28)]
def save(fig, name, lang): fig.tight_layout(); fig.savefig(f'rys_{name}_{lang}.pdf'); plt.close(fig)
for lang, t in L.items():
    # 1. przekątna
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    ns = list(range(2, 11)); ax.plot(ns, [math.log2(math.comb(2*n-2, n-1)) for n in ns], '--', color=TX2, lw=1.2, label=t['es'])
    ax.plot(ns, [n/2 for n in ns], ':', color=TX2, lw=1.2, label=t['er'])
    for n in ns:
        lo, hi = D[n]
        if lo == hi: ax.plot(n, math.log2(lo), 'o', ms=6, color=C[0], mec='white', mew=1)
        else: ax.plot([n, n], [math.log2(lo), math.log2(hi)], color=C[0], lw=2.2, solid_capstyle='round')
    ax.plot([], [], color=C[0], lw=2.2, label=t['znane'])
    ax.set_xlabel(t['n']); ax.set_ylabel(t['diag_y']); ax.set_title(t['diag_t'], fontsize=9.5, color=TX, loc='left'); ax.legend(fontsize=7.5)
    save(fig, 'przekatna', lang)
    # 2. przyrosty
    fig, ax = plt.subplots(figsize=(5.2, 2.9))
    for n in range(3, 8):
        lo = math.log2(D[n][0] / D[n-1][1]); hi = math.log2(D[n][1] / D[n-1][0])
        if abs(hi - lo) < 1e-9: ax.plot(n, lo, 'o', ms=6, color=C[0], mec='white', mew=1); ax.annotate(f'{lo:.3f}', (n, lo), xytext=(6, 3), textcoords='offset points', fontsize=7.5, color=TX)
        else: ax.plot([n, n], [max(lo, 0), hi], color=C[0], lw=2.2, solid_capstyle='round')
    ax.axhline(0.5, color=TX2, ls=':', lw=1.1); ax.text(2.85, 0.56, t['d_lo'], ha='left', fontsize=7.5, color=TX2)
    ax.axhline(math.log2(3.7992), color=TX2, ls='--', lw=1.1); ax.text(2.85, 2.0, t['d_hi'], ha='left', fontsize=7.5, color=TX2)
    ax.set_xlabel(t['n']); ax.set_ylabel(t['d_y']); ax.set_xticks(range(3, 8)); ax.set_xlim(2.7, 7.4); ax.set_ylim(0, 3.6); ax.set_title(t['d_t'], fontsize=9.5, color=TX, loc='left')
    save(fig, 'przyrosty', lang)
    # 3. entropia
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    for i, (k, v) in enumerate(SK.items()):
        xs = [(RR[k] - 1) - n for n, _ in v]; ys = [s for _, s in v]
        ax.plot(xs, ys, '-', color=C[i], lw=2, marker='o', ms=3.5, label=k)
    ax.plot(0, 0.0105, 'D', ms=7, mfc='white', mec=TX, mew=1.4, label=t['e55'])
    ax.axhline(0, color=TX2, lw=0.8); ax.invert_xaxis()
    ax.set_xlabel(t['e_x']); ax.set_ylabel(t['e_y']); ax.set_title(t['e_t'], fontsize=9.5, color=TX, loc='left'); ax.legend(fontsize=7.5, loc='upper left', bbox_to_anchor=(1.01, 1.0))
    save(fig, 'entropia', lang)
    # 4. skupiska (4,4)
    fig, ax = plt.subplots(figsize=(5.2, 2.8))
    ns = sorted(K44); ax.bar(ns, [K44[n][0] for n in ns], color=C[0], width=0.7, label=t['k_y'])
    ax.bar(ns, [K44[n][1] for n in ns], color=C[1], width=0.7, label=t['iz'])
    for n in ns: ax.text(n, K44[n][0] + 0.15, str(K44[n][0]), ha='center', fontsize=7, color=TX)
    ax.set_xticks(ns); ax.set_xlabel(t['k_x']); ax.set_ylabel(t['k_y']); ax.set_title(t['k_t'], fontsize=9.5, color=TX, loc='left'); ax.legend(fontsize=7.5); ax.grid(axis='x', visible=False)
    save(fig, 'skupiska44', lang)
    # 5. mechanizmy
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ys = list(range(len(MECH)))[::-1]
    for y, (nm, so, sa, fr) in zip(ys, MECH):
        ax.barh(y, so, color=C[2], height=0.64, edgecolor='white', lw=1)
        ax.barh(y, sa, left=so, color=C[0], height=0.64, edgecolor='white', lw=1)
        ax.barh(y, fr, left=so + sa, color=C[1], height=0.64, edgecolor='white', lw=1)
    ax.set_yticks(ys); ax.set_yticklabels([m[0] for m in MECH], fontsize=7.5); ax.set_xlim(0, 100); ax.set_xlabel(t['m_x'])
    ax.legend(handles=[Patch(color=C[2], label=t['soft']), Patch(color=C[0], label=t['sat']), Patch(color=C[1], label=t['fru'])], fontsize=7.5, ncol=3, loc='upper center', bbox_to_anchor=(0.5, -0.17)); ax.set_title(t['m_t'], fontsize=9.5, color=TX, loc='left'); ax.grid(axis='y', visible=False)
    save(fig, 'mechanizmy', lang)
    # 6. zera Z_n dla R(3,3)
    fig, ax = plt.subplots(figsize=(5.2, 2.7))
    zz = {3: 3.0, 4: 1.0, 5: 0.0485}
    ax.plot(list(zz), list(zz.values()), '-o', color=C[0], lw=2, ms=6, mec='white', mew=1)
    for n, v in zz.items(): ax.annotate(f'{v:g}', (n, v), xytext=(6, 4), textcoords='offset points', fontsize=7.5, color=TX)
    for n, m in {6: 2, 7: 4}.items():
        ax.plot(n, 0, 's', ms=7, color=C[1], mec='white', mew=1); ax.annotate(f'{t["z0"].split(" (")[0]} ×{m}', (n, 0), xytext=(0, 12), textcoords='offset points', fontsize=7.5, color=TX, ha='center')
    ax.axvline(6, color=TX2, ls=':', lw=1); ax.text(6.05, 2.6, 'n = R(3,3) = 6', fontsize=7.5, color=TX2)
    ax.set_xticks(range(3, 8)); ax.set_xlim(2.7, 7.6); ax.set_xlabel(t['n']); ax.set_ylabel(t['z_y']); ax.set_ylim(-0.25, 3.3); ax.set_title(t['z_t'], fontsize=9.5, color=TX, loc='left')
    save(fig, 'zera33', lang)
print('ok')
