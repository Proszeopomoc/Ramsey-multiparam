# Claude, 30.12.2026: czy sąsiedztwa wierzchołków na brzegu omijają zamrożone grafy rodziny wewnętrznej?
# Wierzchołek v grafu (s,t,R−1): niebieskie sąsiedztwo to graf (s,t−1) na m = n−1−d wierzchołkach (deficyt b = R(s,t−1)−1−m).
# Dla każdego m porównujemy fazę (lód/woda po wybielaniu) grafów, które są sąsiedztwami, z fazą całego katalogu (s,t−1,m),
# ważoną liczbą kopii z etykietami m!/|Aut| (losowanie równomierne).
# Użycie: python sasiedztwa_fazy.py s t brzeg.g6[.gz] katalog_wew_m.g6 rdzenie_m.txt [m2 kat2 rdz2 ...] (trójkami: m katalog rdzenie)
import sys, gzip, collections
import pynauty
s, t, brzeg = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
trojki = sys.argv[4:]
op = lambda p: gzip.open(p, "rt") if p.endswith(".gz") else open(p)

def g6(line):
    b = [ord(c) - 63 for c in line.strip()]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    A = [0] * n; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i] |= 1 << j; A[j] |= 1 << i
            k += 1
    return n, A

def cert_aut(n, adj):
    g = pynauty.Graph(n, adjacency_dict=adj)
    return pynauty.certificate(g), pynauty.autgrp(g)[1]

kat = {}
for q in range(0, len(trojki), 3):
    m, kp, rp = int(trojki[q]), trojki[q + 1], trojki[q + 2]
    gw = {}
    for l in open(rp):
        if l.startswith("G "): _, i, L1, g = l.split(); gw[int(i)] = int(g)
    M = m * (m - 1) // 2; K = {}; wl = 0.0; wlod = 0.0
    for i, l in enumerate(x for x in op(kp) if x.strip()):
        n, A = g6(l); c, a = cert_aut(n, {u: [v for v in range(n) if A[u] >> v & 1] for u in range(n)})
        lod = gw[i] < M; K[c] = lod; wl += 1 / a; wlod += lod / a
    kat[m] = (K, wlod / wl, sum(K.values()), len(K))

uz = collections.defaultdict(lambda: [0, 0, set(), set()])  # m -> [wierzchołków, w tym lód, klasy użyte, klasy lodu użyte]
poza = 0
for l in op(brzeg):
    if not l.strip(): continue
    n, A = g6(l); full = (1 << n) - 1
    for v in range(n):
        Bv = (full ^ A[v]) & ~(1 << v); idx = [u for u in range(n) if Bv >> u & 1]; m = len(idx)
        if m not in kat: continue
        pos = {u: k for k, u in enumerate(idx)}
        adj = {pos[u]: [pos[w] for w in idx if A[u] >> w & 1] for u in idx}
        c, _ = cert_aut(m, adj)
        K = kat[m][0]
        if c not in K: poza += 1; continue
        z = uz[m]; z[0] += 1; z[2].add(c)
        if K[c]: z[1] += 1; z[3].add(c)
print(f"brzeg ({s},{t},{n}); niebieskie sąsiedztwa to grafy ({s},{t - 1},m); spoza katalogów wewnętrznych: {poza}")
for m in sorted(uz):
    K, wl, nl, nk = kat[m]; z = uz[m]
    print(f"m = {m}: sąsiedztw {z[0]}, lód {z[1] / z[0]:.4f} (w katalogu ważonym {wl:.4f}, stosunek {(z[1] / z[0]) / wl if wl else float('nan'):.3f}) | "
          f"użytych klas {len(z[2])} z {nk}, w tym lodu {len(z[3])} z {nl}")
