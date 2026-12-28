# Claude, 28.12.2026: linia kryształu R_cyc (Actions 52391942396) wobec R; dolne/górne granice z literatury.
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
# nazwa, R_cyc, R_min, R_max, faza
D = [('(3,3)', 6, 6, 6, 'K'), ('(3,4)', 9, 9, 9, 'M'), ('(3,5)', 14, 14, 14, 'K'), ('(3,6)', 17, 18, 18, 'M'),
     ('(3,7)', 22, 23, 23, 'S'), ('(3,8)', 27, 28, 28, 'S'), ('(3,9)', 36, 36, 36, 'K'), ('(4,4)', 18, 18, 18, 'K'),
     ('(4,5)', 25, 25, 25, 'S'), ('(3,10)', 39, 40, 41, '?'), ('(4,6)', 34, 36, 40, '?'), ('(5,5)', 42, 43, 46, '5')]
FK = {'K': '#2a6fdb', 'M': '#9a9a9a', 'S': '#e07b00', '?': '#5b6770', '5': '#c0143c'}
T = {'pl': dict(a='a) $R$ wobec kryształu $R_{cyc}$', b='b) poprawka $\\Delta=R-R_{cyc}$', x='$R_{cyc}$ (najlepsze kolorowanie cykliczne)',
                ya='$R(s,t)$', yb='$\\Delta$', K='brzeg: kryształ', M='pośredni', S='szkło', Q='R nieznane (przedział)', F='(5,5): przedział 43–46',
                l0='$R=R_{cyc}$', l1='$R=R_{cyc}+1$'),
     'en': dict(a='a) $R$ against the crystal $R_{cyc}$', b='b) correction $\\Delta=R-R_{cyc}$', x='$R_{cyc}$ (best circulant colouring)',
                ya='$R(s,t)$', yb='$\\Delta$', K='boundary: crystal', M='intermediate', S='glass', Q='R unknown (interval)', F='(5,5): interval 43–46',
                l0='$R=R_{cyc}$', l1='$R=R_{cyc}+1$')}
for L, t in T.items():
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.6))
    a.plot([4, 48], [4, 48], color='#2a6fdb', lw=1.2, alpha=.6); a.plot([4, 48], [5, 49], color='#e07b00', lw=1.2, alpha=.6, ls='--')
    b.axhline(0, color='#2a6fdb', lw=1.2, alpha=.6); b.axhline(1, color='#e07b00', lw=1.2, alpha=.6, ls='--')
    for nm, rc, lo, hi, f in D:
        for ax, y0, y1 in ((a, lo, hi), (b, lo - rc, hi - rc)):
            if hi > lo: ax.plot([rc, rc], [y0, y1], color=FK[f], lw=4 if f == '5' else 3, alpha=.75, solid_capstyle='round')
            ax.scatter(rc, y0, s=150 if f == '5' else 60, marker='*' if f == '5' else 'o', c=FK[f], edgecolors='white', linewidths=1.5, zorder=3)
        dx, dy = {'(3,6)': (-30, 4), '(4,4)': (6, -12), '(3,5)': (-30, 4), '(4,6)': (-34, 4), '(3,9)': (6, -12), '(3,7)': (-30, 4), '(3,10)': (6, -12)}.get(nm, (6, 4))
        a.annotate(nm, (rc, lo), textcoords='offset points', xytext=(dx, dy), fontsize=8)
        b.annotate(nm, (rc, lo - rc), textcoords='offset points', xytext=(-12, 7) if nm not in ('(3,4)', '(3,7)', '(4,4)') else (-12, -14), fontsize=8,
                   color='#c0143c' if f == '5' else 'black', weight='bold' if f == '5' else 'normal')
    a.set_xlabel(t['x']); a.set_ylabel(t['ya']); a.set_title(t['a'], loc='left', fontsize=10); a.grid(alpha=.25)
    b.set_xlabel(t['x']); b.set_ylabel(t['yb']); b.set_title(t['b'], loc='left', fontsize=10); b.grid(alpha=.25)
    b.set_yticks(range(0, 7)); b.set_ylim(-0.6, 6.5)
    h = [Line2D([], [], color='#2a6fdb', lw=1.2, label=t['l0']), Line2D([], [], color='#e07b00', lw=1.2, ls='--', label=t['l1'])] + \
        [Line2D([], [], ls='', marker='o', ms=8, color=FK[f], label=t[f]) for f in 'KMS'] + \
        [Line2D([], [], color=FK['?'], lw=3, label=t['Q']), Line2D([], [], color=FK['5'], lw=4, marker='*', ms=11, label=t['F'])]
    fig.legend(handles=h, loc='lower center', ncol=7, fontsize=8, frameon=False)
    fig.tight_layout(rect=(0, .07, 1, 1)); fig.savefig(f'rys_cyk_{L}.pdf'); fig.savefig(f'rys_cyk_{L}.png', dpi=160); plt.close(fig)
