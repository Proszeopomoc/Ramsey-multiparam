# Claude, 29.12.2026: wszystkie pary R(s,t) z policzoną linią kryształu R_cyc (pełny przegląd cykliczny,
# Actions 52391942396 i 52405344783) na osi (R_cyc, Δ). Granice R z research/claude/sprawdzarka.
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
D = [(f'(2,{t})', t, t, t, 'w2') for t in range(2, 11)] + [
     ('(3,3)', 6, 6, 6, 'd'), ('(3,4)', 9, 9, 9, 'd'), ('(3,5)', 14, 14, 14, 'd'), ('(3,6)', 17, 18, 18, 'd'),
     ('(3,7)', 22, 23, 23, 'd'), ('(3,8)', 27, 28, 28, 'd'), ('(3,9)', 36, 36, 36, 'd'), ('(4,4)', 18, 18, 18, 'd'),
     ('(4,5)', 25, 25, 25, 'd'), ('(3,10)', 39, 40, 41, 'n'), ('(3,11)', 46, 47, 50, 'n'), ('(3,12)', 49, 53, 59, 'n'),
     ('(4,6)', 34, 36, 40, 'n'), ('(4,7)', 47, 49, 58, 'n'), ('(5,5)', 42, 43, 46, '5'), ('(5,6)', 57, 59, 85, 'n'), ('(3,13)', 58, 61, 68, 'n'),
     ('(4,9)', 69, 73, 105, 'c'), ('(4,8)', 54, 59, 79, 'c'), ('(5,7)', 80, 80, 133, 'c')]
K = {'w2': '#9a9a9a', 'd': '#2a6fdb', 'n': '#e07b00', '5': '#c0143c', 'c': '#7a1fa2'}
T = {'pl': dict(x='$R_{cyc}$: najlepsze kolorowanie cykliczne (kryształ)', y='poprawka $\\Delta = R - R_{cyc}$',
                w2='$(2,t)$: $\\Delta=0$ (trywialnie)', d='R znane dokładnie', n='R nieznane: przedział $\\Delta$',
                f5='(5,5): $\\Delta\\in[1,4]$', c='$R_{cyc}$ tylko oszacowane: (4,8) $\\leq 54$, (4,9) $69^\\dagger$, (5,7) $\\geq 80$', tt='Wszystkie pary z policzoną linią kryształu'),
     'en': dict(x='$R_{cyc}$: best circulant colouring (crystal)', y='correction $\\Delta = R - R_{cyc}$',
                w2='$(2,t)$: $\\Delta=0$ (trivial)', d='R known exactly', n='R unknown: interval of $\\Delta$',
                f5='(5,5): $\\Delta\\in[1,4]$', c='$R_{cyc}$ only bounded: (4,8) $\\leq 54$, (4,9) $69^\\dagger$, (5,7) $\\geq 80$', tt='All pairs with a computed crystal line')}
for L, t in T.items():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    for nm, rc, lo, hi, f in D:
        y0, y1 = lo - rc, hi - rc
        if hi > lo: ax.plot([rc, rc], [y0, y1], color=K[f], lw=4 if f == '5' else 3, alpha=.7, solid_capstyle='round')
        ax.scatter(rc, y0, s=150 if f == '5' else 50, marker='*' if f == '5' else 'o', c=K[f], edgecolors='white', linewidths=1.5, zorder=3)
        if f != 'w2' or nm in ('(2,2)', '(2,10)'):
            dx, dy = {'(3,4)': (-10, -14), '(4,4)': (-10, -14), '(3,7)': (-10, -14), '(3,5)': (-8, -14), '(3,10)': (-14, -14), '(4,5)': (-10, 8),
                      '(3,3)': (-10, 8), '(3,9)': (-10, 8), '(2,10)': (2, 8), '(2,2)': (-10, -14)}.get(nm, (6, -3))
            ax.annotate(nm, (rc, y0), textcoords='offset points', xytext=(dx, dy), fontsize=8,
                        color='#c0143c' if f == '5' else 'black', weight='bold' if f == '5' else 'normal')
    ax.axhline(0, color='#2a6fdb', lw=1, alpha=.4); ax.axhline(1, color='#e07b00', lw=1, alpha=.4, ls='--')
    ax.set_xlabel(t['x']); ax.set_ylabel(t['y']); ax.set_title(t['tt'], loc='left', fontsize=10); ax.grid(alpha=.25)
    ax.set_ylim(-1, 12.5); [ax.annotate(f'↑ {u}', (x, 12.2), fontsize=7, ha='center', va='top', color='#555') for x, u in ((57, 28), (69, 36), (54, 25), (80, 53))]
    h = [Line2D([], [], ls='', marker='o', ms=8, color=K['w2'], label=t['w2']), Line2D([], [], ls='', marker='o', ms=8, color=K['d'], label=t['d']),
         Line2D([], [], color=K['n'], lw=3, marker='o', label=t['n']), Line2D([], [], color=K['5'], lw=4, marker='*', ms=11, label=t['f5']),
         Line2D([], [], color=K['c'], lw=3, marker='o', label=t['c'])]
    ax.legend(handles=h, loc='upper left', fontsize=8)
    fig.tight_layout(); fig.savefig(f'rys_wszystkie_{L}.pdf'); fig.savefig(f'rys_wszystkie_{L}.png', dpi=160); plt.close(fig)
