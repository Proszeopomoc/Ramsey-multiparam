# Claude, 28.12.2026: dwie osie brzegu: entropia konfiguracyjna × symetria (2D) oraz + ładunek c (3D).
# Dane: research/claude/krysztal (Actions 52388244422) i research/claude/entropia (brzeg.py).
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, math
from matplotlib.patches import Patch
# nazwa, s_k na brzegu, śr. log2|Aut|, ładunek c, faza
D = [('(3,3)', math.log2(0.1)/10, 3.32, 0, 'K'), ('(3,4)', -0.043, 3.00, 1, 'M'), ('(3,5)', -0.073, 5.70, 0, 'K'),
     ('(3,6)', 0.014, 1.14, 2, 'M'), ('(3,7)', 0.032, 0.34, 2, 'S'), ('(3,8)', 0.054, 0.01, 3, 'S'),
     ('(3,9)', -0.013, 7.71, 1, 'K'), ('(4,4)', -0.052, 7.09, 0, 'K'), ('(4,5)', 0.067, 0.03, 7, 'S')]
P55 = ('(5,5)', 0.0105, 0.35)
KOL = {'K': '#2a6fdb', 'M': '#8a8a8a', 'S': '#e07b00'}
T = {'pl': dict(K='kryształ (1 graf, symetryczny)', M='pośredni', S='szkło (wiele grafów bez symetrii)',
                P='(5,5): katalog częściowy', x='entropia konfiguracyjna na brzegu $s_k$ [bit/krawędź]',
                y='symetria: średnie $\\log_2|\\mathrm{Aut}|$', z='ładunek $c(s,t)$', c55='$c(5,5)\\in[0,7]$ (7 gdy R=43)'),
     'en': dict(K='crystal (1 graph, symmetric)', M='intermediate', S='glass (many graphs, no symmetry)',
                P='(5,5): partial catalogue', x='configurational entropy at the boundary $s_k$ [bit/edge]',
                y='symmetry: mean $\\log_2|\\mathrm{Aut}|$', z='charge $c(s,t)$', c55='$c(5,5)\\in[0,7]$ (7 if R=43)')}
for L, t in T.items():
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    for nm, s, a, c, f in D:
        ax.scatter(s, a, s=70, c=KOL[f], edgecolors='white', linewidths=2, zorder=3)
        off = {'(3,7)': (-10, 9), '(3,8)': (-22, -14), '(4,5)': (4, 8), '(3,9)': (-38, -4), '(4,4)': (-38, -4)}.get(nm, (7, 4))
        ax.annotate(nm, (s, a), textcoords='offset points', xytext=off, fontsize=9)
    ax.scatter(P55[1], P55[2], s=110, marker='*', c='#c0143c', edgecolors='white', linewidths=1.5, zorder=4)
    ax.annotate(P55[0], (P55[1], P55[2]), textcoords='offset points', xytext=(-40, 8), fontsize=9, weight='bold', color='#c0143c')
    ax.axvline(0, color='#bbb', lw=1, zorder=1); ax.grid(alpha=.25)
    ax.set_xlabel(t['x']); ax.set_ylabel(t['y'])
    ax.legend(handles=[Patch(color=KOL['K'], label=t['K']), Patch(color=KOL['M'], label=t['M']),
                       Patch(color=KOL['S'], label=t['S']), Patch(color='#c0143c', label=t['P'])],
              fontsize=8, loc='center left', bbox_to_anchor=(0.03, 0.72))
    fig.tight_layout(); fig.savefig(f'rys_osie2d_{L}.pdf'); fig.savefig(f'rys_osie2d_{L}.png', dpi=170); plt.close(fig)
    fig = plt.figure(figsize=(6.6, 5.4)); ax = fig.add_subplot(projection='3d')
    for nm, s, a, c, f in D:
        ax.scatter(s, a, c, s=60, c=KOL[f], depthshade=False)
        ax.plot([s, s], [a, a], [0, c], color=KOL[f], lw=1, alpha=.5)
        if nm in ('(3,4)', '(3,6)', '(3,7)', '(3,8)'): continue
        ax.text(s, a, c + 0.3, nm, fontsize=8)
    ax.text(-0.02, 3.2, 3.6, '(3,4) c=1   (3,6) c=2\n(3,7) c=2   (3,8) c=3', fontsize=7.5)
    ax.plot([P55[1]] * 2, [P55[2]] * 2, [0, 7], color='#c0143c', lw=3, alpha=.8)
    ax.scatter(P55[1], P55[2], 7, s=120, marker='*', c='#c0143c', depthshade=False)
    ax.text(P55[1], P55[2], 7.4, '(5,5)', fontsize=9, weight='bold', color='#c0143c')
    ax.set_xlabel(t['x'], fontsize=8, labelpad=8); ax.set_ylabel(t['y'], fontsize=8, labelpad=8); ax.set_zlabel(t['z'], fontsize=8)
    ax.view_init(elev=8, azim=-58); ax.set_xticks([-0.3, -0.2, -0.1, 0.0]); ax.set_zlim(0, 7.8)
    ax.legend(handles=[Patch(color=KOL['K'], label=t['K']), Patch(color=KOL['M'], label=t['M']),
                       Patch(color=KOL['S'], label=t['S']), Patch(color='#c0143c', label=t['c55'])],
              fontsize=7, loc='upper left')
    fig.tight_layout(); fig.savefig(f'rys_osie3d_{L}.pdf'); fig.savefig(f'rys_osie3d_{L}.png', dpi=170); plt.close(fig)
