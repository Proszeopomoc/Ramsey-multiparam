# Claude, 29.12.2026: które sondy mierzą to samo? Wartości na brzegu n = R−1 (dla (5,5): katalog 42) z wcześniejszych
# przebiegów (źródła w komentarzach), plus rozrzut stopni liczony tu z danych. Korelacja rang Spearmana między sondami
# (8 rodzin, eksploracyjnie) i grupy |ρ| ≥ 0.8. Kontrola tożsamości: rozrzut ładunków lokalnych = rozrzut stopni.
import sys, gzip, numpy as np
F = ['(3,5)', '(3,6)', '(3,7)', '(3,8)', '(3,9)', '(4,4)', '(4,5)', '(5,5)']
N = np.nan
S = {  # sonda: wartości w kolejności F
 'symetria log2|Aut|':        [5.70, 1.14, 0.34, 0.01, 7.71, 7.09, 0.03, 0.35],   # krysztal 52388244422
 'różne wartości własne/n':   [0.308, 0.916, 0.974, 1.000, 0.229, 0.176, 0.999, 1.000],  # spektroskopia 52408446252
 'krzyżowania przy obrocie':  [1, 0, 0, 0, 1, 1, 0, 0],                         # obrot 52481829400 (1 = wszystkie pary)
 'niedobór chaosu <r>':       [N, -0.082, -0.089, -0.038, -0.164, N, -0.060, -0.067],  # 52408446252 (graf − kontrola)
 'lokalizacja IPR/kontrola':  [0.98, 0.96, 0.98, 0.96, 0.88, 1.08, 1.00, 0.83],
 'sztywność λ2/kontrola':     [1.80, 1.48, 1.36, 1.33, 1.41, 1.29, 1.10, 0.97],
 'pryzmat K4/kontrola':       [N, 0.88, 0.70, 0.98, N, N, 0.60, 0.63],            # kwarc 52413211928
 'namagnesowanie |M|':        [0, 0.824, 0.772, 1.224, N, 0, 0.737, 0.158],      # magnes 52477217496
 'rozrzut ładunków q':        [0, 0.361, 0.393, 0.461, N, 0, 0.657, 0.875],
 'lawina (średnia)':          [0.28, 0.39, 0.48, 0.43, 0.24, 0.00, 0.92, 1.27],   # lawiny 52414920632
 'krawędzie miękkie':         [0, 0.014, 0.028, 0.021, 0, 0, 0.036, 0.007],
 'energia atomu (min)':       [4, 3, 2, 3, 8, 12, 3, 2],                         # symulacje 52485195678
 'sztywność atomów':          [0.857, 0.815, 0.845, 0.857, 0.889, 0.857, 0.734, 0.810],  # atomy 52471114378
 'entropia s_k':              [-0.073, 0.014, 0.032, 0.054, -0.013, -0.052, 0.067, 0.0105],  # entropia
 'przeniesienie F/kontrola':  [0.33, 1.15, 1.21, 1.03, 1.02, 0.17, 1.08, 1.17],   # symulacje (światłowód)
}
def g6deg(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    d = np.zeros(n); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: d[i] += 1; d[j] += 1
            k += 1
    return d
D = sys.argv[1]; pl = ['r35_13.g6', 'r36_17.g6', 'r37_22.g6', 'r38_27.g6.gz', 'r39_35.g6', 'r44_17.g6', 'r45_24.g6.gz', 'r55_42some.g6']
sd = []
for f in pl:
    L = [l.strip() for l in (gzip.open if f.endswith('.gz') else open)(f'{D}/{f}', 'rt') if l.strip()][:3000]
    sd.append(float(np.mean([g6deg(l).std() for l in L])))
S['rozrzut stopni'] = sd
print("rozrzut stopni (śr. odch. std):", dict(zip(F, [round(x, 3) for x in sd])))
print("tożsamość: rozrzut ładunków q = rozrzut stopni czerwonych (q_v = deg_cz(v) − stała):",
      [f"{a}:{b}" for a, b in zip(S['rozrzut ładunków q'], [round(x, 3) for x in sd])])
def rangi(x): x = np.array(x, float); r = np.full(len(x), np.nan); ok = ~np.isnan(x); r[ok] = np.argsort(np.argsort(x[ok])); return r
def rho(a, b):
    a, b = np.array(a, float), np.array(b, float); ok = ~np.isnan(a) & ~np.isnan(b)
    if ok.sum() < 5: return np.nan
    ra, rb = rangi(a[ok]), rangi(b[ok]); return float(np.corrcoef(ra, rb)[0, 1])
K = list(S); M = np.array([[rho(S[a], S[b]) for b in K] for a in K])
print("\nkorelacje Spearmana |ρ| ≥ 0.8 (para: ρ, liczba rodzin):")
for i in range(len(K)):
    for j in range(i + 1, len(K)):
        if not np.isnan(M[i, j]) and abs(M[i, j]) >= 0.8:
            ok = int(np.sum(~np.isnan(np.array(S[K[i]], float)) & ~np.isnan(np.array(S[K[j]], float))))
            print(f"  {K[i]} ~ {K[j]}: {M[i,j]:+.2f} ({ok})")
# grupy: składowe spójne grafu |ρ| ≥ 0.8
par = list(range(len(K)))
def fd(x):
    while par[x] != x: x = par[x]
    return x
for i in range(len(K)):
    for j in range(i + 1, len(K)):
        if not np.isnan(M[i, j]) and abs(M[i, j]) >= 0.8: par[fd(i)] = fd(j)
gr = {}
for i in range(len(K)): gr.setdefault(fd(i), []).append(K[i])
print("\ngrupy sond (|ρ| ≥ 0.8, eksploracyjnie, 8 rodzin):")
for g in sorted(gr.values(), key=len, reverse=True): print("  • " + " | ".join(g))
np.save('/tmp/rho.npy', M); open('/tmp/rho_k.txt', 'w').write('\n'.join(K))
if len(sys.argv) > 2:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    for L, tr in (('pl', lambda k: k), ('en', None)):
        EN = {'symetria log2|Aut|': 'symmetry log2|Aut|', 'różne wartości własne/n': 'distinct eigenvalues/n', 'krzyżowania przy obrocie': 'crossings under rotation',
              'niedobór chaosu <r>': 'level-repulsion deficit <r>', 'lokalizacja IPR/kontrola': 'localisation IPR/control', 'sztywność λ2/kontrola': 'stiffness λ2/control',
              'pryzmat K4/kontrola': 'prism K4/control', 'namagnesowanie |M|': 'magnetisation |M|', 'rozrzut ładunków q': 'spread of charges q',
              'lawina (średnia)': 'avalanche (mean)', 'krawędzie miękkie': 'soft edges', 'energia atomu (min)': 'atom energy (min)',
              'sztywność atomów': 'atom stiffness', 'entropia s_k': 'entropy s_k', 'przeniesienie F/kontrola': 'transfer F/control', 'rozrzut stopni': 'degree spread'}
        lab = K if L == 'pl' else [EN[k] for k in K]
        fig, ax = plt.subplots(figsize=(9, 7.6)); im = ax.imshow(M, cmap='RdBu_r', vmin=-1, vmax=1)
        ax.set_xticks(range(len(K)), lab, rotation=60, ha='right', fontsize=8); ax.set_yticks(range(len(K)), lab, fontsize=8)
        for i in range(len(K)):
            for j in range(len(K)):
                if not np.isnan(M[i, j]): ax.text(j, i, f"{M[i,j]:.1f}", ha='center', va='center', fontsize=6, color='white' if abs(M[i, j]) > .6 else 'black')
        fig.colorbar(im, ax=ax, shrink=.7, label='Spearman ρ'); fig.tight_layout(); fig.savefig(f"{sys.argv[2]}_{L}.pdf"); fig.savefig(f"{sys.argv[2]}_{L}.png", dpi=150); plt.close(fig)
# --- składowe główne (sondy pełne na 8 rodzinach) i grupowanie średnim wiązaniem (bez łańcuchowania)
P = [k for k in K if not np.any(np.isnan(np.array(S[k], float)))]
X = np.array([S[k] for k in P], float).T; X = (X - X.mean(0)) / X.std(0)
U, sv, Vt = np.linalg.svd(X, full_matrices=False); var = sv ** 2 / np.sum(sv ** 2)
print(f"\nskładowe główne ({len(P)} sond pełnych): udział wariancji PC1 {var[0]:.2f}, PC2 {var[1]:.2f}, PC3 {var[2]:.2f}")
for c in range(3):
    o = np.argsort(-np.abs(Vt[c])); print(f"  PC{c+1}: " + ", ".join(f"{P[i]} {Vt[c,i]:+.2f}" for i in o[:6]))
    print(f"        wartości rodzin: " + ", ".join(f"{f} {U[j,c]*sv[c]:+.2f}" for j, f in enumerate(F)))
Kp = [K.index(p) for p in P]; Mp = np.abs(M[np.ix_(Kp, Kp)]); gr = [[i] for i in range(len(P))]
while True:
    best = None
    for a in range(len(gr)):
        for b in range(a + 1, len(gr)):
            v = np.mean([Mp[i, j] for i in gr[a] for j in gr[b]])
            if best is None or v > best[0]: best = (v, a, b)
    if best is None or best[0] < 0.8: break
    _, a, b = best; gr[a] += gr[b]; del gr[b]
print("\ngrupy (średnie |ρ| w grupie ≥ 0.8):")
for g in sorted(gr, key=len, reverse=True): print("  • " + " | ".join(P[i] for i in g))
