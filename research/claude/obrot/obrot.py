# Claude, 29.12.2026: obrót o 1° do 360° na jednym grafie z każdej rodziny (pierwszy graf z pliku brzegowego).
# A. Metoda obracanego kryształu: wierzchołki na płaszczyźnie z dwóch modów własnych A (drugi największy moduł wartości,
#    przy degeneracji — jego przestrzeń własna). Detektor obracany co 1°: I(φ) = liczba krawędzi (czerwonych) o kierunku
#    w [φ, φ+1°) (kierunki mod 180°). Miary: liczba zajętych kierunków (z 360 kanałów po 0.5°) i entropia rozkładu kierunków.
# B. Obrót w przestrzeni kolorów: H(θ) = cos θ · A_cz − sin θ · A_nb, θ = 0..359°. Przy kątach ogólnych (nie wielokrotności 45°):
#    pary sąsiednich poziomów, które gdzieś się dokładnie krzyżują (dla grafów regularnych A i A_nb komutują) i mediana najmniejszej przerwy (odpychanie poziomów).
import sys, gzip, numpy as np
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n)); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def plaszczyzna(A):
    w, V = np.linalg.eigh(A); order = np.argsort(-np.abs(w)); i = order[1]   # pomijamy największy (stały) mod
    deg = np.isclose(w, w[i], atol=1e-8); idx = np.nonzero(deg)[0]
    if len(idx) < 2: idx = [i, order[2]]
    return V[:, idx[0]], V[:, idx[1]], int(deg.sum())
def laue(A):
    x, y, krot = plaszczyzna(A); n = len(A); I = np.zeros(360)
    for u in range(n):
        for v in range(u + 1, n):
            if A[u, v]:
                ang = np.degrees(np.arctan2(y[v] - y[u], x[v] - x[u])) % 180; I[int(ang * 2) % 360] += 1   # 0.5° na kanał, 360 kanałów = 180°
    p = I / I.sum(); ent = -sum(q * np.log2(q) for q in p if q > 0)          # entropia kierunków (bity; 8.49 = wszystkie 360 kanałów)
    zaj = int(np.sum(I > 0)); return I, (zaj, ent), krot
def przeplyw(A):
    B = 1 - A - np.eye(len(A)); E = []
    for t in range(360):
        th = np.radians(t); E.append(np.linalg.eigvalsh(np.cos(th) * A - np.sin(th) * B))
    E = np.array(E); ogolne = [t for t in range(360) if t % 45]          # bez kątów szczególnych 0°, 45°, 90°, …
    gaps = np.diff(E[ogolne], axis=1); return E, int(np.sum(np.min(gaps, axis=0) < 1e-9)), float(np.median(np.min(gaps, axis=1)))
D = sys.argv[1]; wyn = {}
for nm, f in [('(3,5) kryształ', 'r35_13.g6'), ('(4,4) kryształ', 'r44_17.g6'), ('(3,9) kryształ', 'r39_35.g6'), ('(3,6) pośredni', 'r36_17.g6'),
              ('(3,7) szkło', 'r37_22.g6'), ('(3,8) szkło', 'r38_27.g6.gz'), ('(4,5) szkło', 'r45_24.g6.gz'), ('(5,5)* szkło', 'r55_42some.g6')]:
    l = next(l for l in (gzip.open if f.endswith('.gz') else open)(f'{D}/{f}', 'rt') if l.strip()).strip()
    A = g6(l); I, m, krot = laue(A); E, x, gmin = przeplyw(A); wyn[nm] = (I, E)
    print(f"{nm}: n={len(A)}; A) kierunków krawędzi zajętych {m[0]}/360, entropia kierunków {m[1]:.2f} bitu, krotność modu {krot}; "
          f"B) par sąsiednich poziomów, które gdzieś się dokładnie krzyżują {x} z {len(A)-1}, mediana najmniejszej przerwy {gmin:.3f}", flush=True)
if len(sys.argv) > 2:
    import os
    if os.environ.get('JEZYK') == 'en':
        tr = lambda k: k.replace('kryształ', 'crystal').replace('pośredni', 'intermediate').replace('szkło', 'glass')
        wyn = {tr(k): v for k, v in wyn.items()}
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    nms = list(wyn); fig = plt.figure(figsize=(16, 4.4))
    for i, nm in enumerate(nms):
        ax = fig.add_subplot(1, len(nms), i + 1, projection='polar'); I = wyn[nm][0]
        th = np.radians(np.arange(360) / 2); ax.fill(np.concatenate([th, th + np.pi]), np.concatenate([I, I]), color='#e07b00' if ('szkło' in nm or 'glass' in nm) else '#2a6fdb', alpha=.8)
        ax.set_xticks([]); ax.set_yticks([]); ax.set_title(nm, fontsize=9)
    fig.tight_layout(); fig.savefig(sys.argv[2] + '_laue.png', dpi=140); plt.close(fig)
    fig, axs = plt.subplots(2, 4, figsize=(15, 7))
    for ax, nm in zip(axs.ravel(), nms):
        E = wyn[nm][1]; ax.plot(np.arange(360), E, color='#2a6fdb' if ('kryształ' in nm or 'crystal' in nm) else '#e07b00', lw=.6)
        ax.set_title(nm, fontsize=9); ax.set_xticks([0, 90, 180, 270, 360]); ax.set_xlabel('θ [°]', fontsize=8); ax.grid(alpha=.2)
    fig.tight_layout(); fig.savefig(sys.argv[2] + '_przeplyw.png', dpi=140); plt.close(fig)
