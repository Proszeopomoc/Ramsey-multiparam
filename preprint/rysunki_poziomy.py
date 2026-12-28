# Claude, 29.12.2026: niedobór chaosu <r>_brzeg - <r>_kontrola w miarę zbliżania się do brzegu (Actions 52410260283)
# i na samym brzegu dla wszystkich rodzin (52408446252).
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
W = {'(3,5)': [(5, -.004), (4, -.035), (3, -.048), (2, -.064), (1, -.114)],
     '(3,6)': [(5, -.005), (4, -.001), (3, -.005), (2, -.031), (1, -.065), (0, -.111)],
     '(4,4)': [(5, -.005), (4, -.016), (3, -.019), (2, -.020), (1, -.016)]}
B = [('(3,6)', -.111), ('(3,7)', -.089), ('(3,8)', -.038), ('(4,5)', -.060), ('(4,6)*', -.046), ('(5,5)*', -.067)]
KOL = {'(3,5)': '#2a6fdb', '(3,6)': '#e07b00', '(4,4)': '#1a9e77'}
T = {'pl': dict(a='a) zbliżanie się do brzegu', b='b) na samym brzegu $n=R-1$', x='odległość od brzegu $R-1-n$',
                y='$\\langle r\\rangle_{\\mathrm{graf}}-\\langle r\\rangle_{\\mathrm{kontrola}}$', n='* katalog częściowy'),
     'en': dict(a='a) approaching the boundary', b='b) at the boundary $n=R-1$', x='distance to the boundary $R-1-n$',
                y='$\\langle r\\rangle_{\\mathrm{graph}}-\\langle r\\rangle_{\\mathrm{control}}$', n='* partial catalogue')}
for L, t in T.items():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4), gridspec_kw={'width_ratios': [3, 2]})
    for k, v in W.items():
        a.plot([x for x, _ in v], [y for _, y in v], '-o', color=KOL[k], lw=2, ms=6, mec='white', label=k)
        x, y = v[-1]; a.annotate(k, (x, y), textcoords='offset points', xytext=(6, -3), fontsize=8)
    a.axhline(0, color='#999', lw=1); a.invert_xaxis(); a.set_xlabel(t['x']); a.set_ylabel(t['y']); a.grid(alpha=.25)
    a.set_title(t['a'], loc='left', fontsize=10)
    b.bar(range(len(B)), [y for _, y in B], color=['#c0143c' if '5,5' in k else '#8a8a8a' for k, _ in B], width=.6)
    b.set_xticks(range(len(B)), [k for k, _ in B], fontsize=8); b.axhline(0, color='#999', lw=1); b.grid(alpha=.25, axis='y')
    b.set_title(t['b'], loc='left', fontsize=10); b.text(0.98, 0.02, t['n'], transform=b.transAxes, ha='right', fontsize=7)
    b.set_ylim(a.get_ylim())
    fig.tight_layout(); fig.savefig(f'rys_poziomy_{L}.pdf'); fig.savefig(f'rys_poziomy_{L}.png', dpi=160); plt.close(fig)
