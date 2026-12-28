# Claude, 28.12.2026: rodziny połączone liniami (wiersz s=3, wiersz s=4, przekątna), faza kolorem znacznika;
# (5,5) osobnym kolorem; automatyczny test, czy (5,5) leży na którejś linii (tolerancja 3% zakresu osi).
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, math
from matplotlib.lines import Line2D
P = {'(3,3)': (math.log2(.1)/10, 3.32, 5, 'K'), '(3,4)': (-.043, 3.00, 8, 'M'), '(3,5)': (-.073, 5.70, 13, 'K'),
     '(3,6)': (.014, 1.14, 17, 'M'), '(3,7)': (.032, .34, 22, 'S'), '(3,8)': (.054, .01, 27, 'S'),
     '(3,9)': (-.013, 7.71, 35, 'K'), '(4,4)': (-.052, 7.09, 17, 'K'), '(4,5)': (.067, .03, 24, 'S')}
F55 = (.0105, .35, 42)
LIN = {'s=3': ['(3,3)', '(3,4)', '(3,5)', '(3,6)', '(3,7)', '(3,8)', '(3,9)'], 's=4': ['(4,4)', '(4,5)'],
       'diag': ['(3,3)', '(4,4)']}
LK = {'s=3': '#5b6770', 's=4': '#1a9e77', 'diag': '#b07cc6'}
FK = {'K': '#2a6fdb', 'M': '#9a9a9a', 'S': '#e07b00'}
HIT, MISS = '#d4145a', '#7a1fa2'
def odl(p, a, b, sx, sy):  # odległość punktu od odcinka w osiach znormalizowanych
    px, py = p[0]/sx, p[1]/sy; ax, ay = a[0]/sx, a[1]/sy; bx, by = b[0]/sx, b[1]/sy
    dx, dy = bx-ax, by-ay; t = max(0, min(1, ((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy)))
    return math.hypot(px-ax-t*dx, py-ay-t*dy), t
T = {'pl': dict(a='a) entropia × symetria', b='b) rozmiar brzegu × symetria', x1='entropia konfiguracyjna $s_k$ [bit/krawędź]',
                x2='rozmiar brzegu $n=R-1$', y='symetria: średnie $\\log_2|\\mathrm{Aut}|$', r3='rodzina $(3,t)$', r4='rodzina $(4,t)$',
                d='przekątna $(k,k)$', K='kryształ', M='pośredni', S='szkło', hit='(5,5) na linii', miss='(5,5) poza liniami'),
     'en': dict(a='a) entropy × symmetry', b='b) boundary size × symmetry', x1='configurational entropy $s_k$ [bit/edge]',
                x2='boundary size $n=R-1$', y='symmetry: mean $\\log_2|\\mathrm{Aut}|$', r3='family $(3,t)$', r4='family $(4,t)$',
                d='diagonal $(k,k)$', K='crystal', M='intermediate', S='glass', hit='(5,5) on a line', miss='(5,5) off all lines')}
raport = []
for L, t in T.items():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    for k, (ax, ix, sx) in enumerate(((axs[0], 0, .40), (axs[1], 2, 37.0))):
        for nm, ch in LIN.items():
            xs = [P[c][ix] for c in ch]; ys = [P[c][1] for c in ch]
            ax.plot(xs, ys, color=LK[nm], lw=2, zorder=2)
        for c, v in P.items():
            ax.scatter(v[ix], v[1], s=70, c=FK[v[3]], edgecolors='white', linewidths=2, zorder=3)
            ax.annotate(c, (v[ix], v[1]), textcoords='offset points', xytext=(-14, -15) if (c == '(3,8)' and k == 0) else (6, 5), fontsize=8)
        p = (F55[ix], F55[1]); best = None
        for nm, ch in LIN.items():
            if nm == 'diag' and k == 1: continue  # przekątna w b) i tak kończy się w (5,5) - nie liczymy
            for a, b in zip(ch, ch[1:]):
                d, tt = odl(p, (P[a][ix], P[a][1]), (P[b][ix], P[b][1]), sx, 8.0)
                if best is None or d < best[0]: best = (d, a, b, tt)
        trafia = best[0] < .03
        if L == 'pl': raport.append(f"panel {'ab'[k]}: najbliższy odcinek {best[1]}–{best[2]}, odległość {best[0]*100:.1f}% zakresu -> {'NA LINII' if trafia else 'poza'}")
        ax.scatter(*p, s=170, marker='*', c=HIT if trafia else MISS, edgecolors='white', linewidths=1.5, zorder=5)
        ax.annotate('(5,5)', p, textcoords='offset points', xytext=(-34, 8), fontsize=9, weight='bold', color=HIT if trafia else MISS)
        if k == 1:  # przekątna (3,3)-(4,4)-(5,5) jako linia przerywana do (5,5)
            ax.plot([P['(4,4)'][2], F55[2]], [P['(4,4)'][1], F55[1]], color=LK['diag'], lw=2, ls='--', zorder=2)
        ax.grid(alpha=.25); ax.set_ylabel(t['y']); ax.set_xlabel(t['x1'] if k == 0 else t['x2']); ax.set_title(t['a'] if k == 0 else t['b'], fontsize=10, loc='left')
    h = [Line2D([], [], color=LK['s=3'], lw=2, label=t['r3']), Line2D([], [], color=LK['s=4'], lw=2, label=t['r4']),
         Line2D([], [], color=LK['diag'], lw=2, label=t['d'])] + \
        [Line2D([], [], ls='', marker='o', ms=8, color=FK[f], label=t[f]) for f in 'KMS'] + \
        [Line2D([], [], ls='', marker='*', ms=12, color=HIT, label=t['hit']), Line2D([], [], ls='', marker='*', ms=12, color=MISS, label=t['miss'])]
    fig.legend(handles=h, loc='lower center', ncol=8, fontsize=8, frameon=False)
    fig.tight_layout(rect=(0, .07, 1, 1)); fig.savefig(f'rys_rodziny_{L}.pdf'); fig.savefig(f'rys_rodziny_{L}.png', dpi=160); plt.close(fig)
print('\n'.join(raport))
