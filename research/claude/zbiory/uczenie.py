# Claude, 30.12.2026: krok 1 nauki ładunku — które klasy rodziny wewnętrznej bywają sąsiedztwem wierzchołka na brzegu?
# Dla katalogu wewnętrznego (s',t',m) liczymy cechy każdej klasy i etykietę „użyta jako sąsiedztwo w brzegu (s,t,R−1)”,
# a potem AUC każdej cechy (1 = cecha idealnie oddziela użyte od nieużytych, 0,5 = nic nie mówi).
# Użycie: python uczenie.py s t brzeg.g6 strona(czerwone|niebieskie) m katalog_wew.g6 rdzenie_wew.txt
import sys, math, collections
import pynauty
s, t, brzeg, strona, mm, kat, rdz = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], int(sys.argv[5]), sys.argv[6], sys.argv[7]

def g6(line):
    b = [ord(c) - 63 for c in line.strip()]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    A = [0] * n; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i] |= 1 << j; A[j] |= 1 << i
            k += 1
    return n, A

def cert(n, A):
    return pynauty.certificate(pynauty.Graph(n, adjacency_dict={u: [v for v in range(n) if A[u] >> v & 1] for u in range(n)}))

uzyte = collections.Counter()
for l in open(brzeg):
    if not l.strip(): continue
    n, A = g6(l); full = (1 << n) - 1
    for v in range(n):
        N = A[v] if strona == "czerwone" else (full ^ A[v]) & ~(1 << v)
        idx = [u for u in range(n) if N >> u & 1]
        if len(idx) != mm: continue
        pos = {u: k for k, u in enumerate(idx)}
        B = [0] * mm
        for u in idx:
            for w in idx:
                if A[u] >> w & 1: B[pos[u]] |= 1 << pos[w]
        uzyte[cert(mm, B)] += 1

gw = {}; L1 = {}
for l in open(rdz):
    if l.startswith("G "): _, i, a, b = l.split(); gw[int(i)] = int(b); L1[int(i)] = int(a)
M = mm * (mm - 1) // 2
cechy = ["krawędzie", "rozpiętość stopni", "log2 |Aut|", "luz L1", "wolne krawędzie (rdzeń)", "lód (0/1)"]
X = []; y = []
for i, l in enumerate(x for x in open(kat) if x.strip()):
    n, A = g6(l); deg = [bin(a).count("1") for a in A]
    g = pynauty.Graph(n, adjacency_dict={u: [v for v in range(n) if A[u] >> v & 1] for u in range(n)})
    c = pynauty.certificate(g); a = pynauty.autgrp(g)[1]
    X.append([sum(deg) // 2, max(deg) - min(deg), math.log2(a), L1[i], gw[i], int(gw[i] < M)]); y.append(int(c in uzyte))

def auc(xs, ys):
    p = [x for x, q in zip(xs, ys) if q]; nn = [x for x, q in zip(xs, ys) if not q]
    if not p or not nn: return float("nan")
    allv = sorted(set(xs)); rank = {}; pos = 0
    cnt = collections.Counter(xs)
    for v in allv: rank[v] = pos + (cnt[v] + 1) / 2; pos += cnt[v]
    return (sum(rank[x] for x in p) - len(p) * (len(p) + 1) / 2) / (len(p) * len(nn))

print(f"brzeg ({s},{t}), {strona} sąsiedztwa, m = {mm}: klas wewnętrznych {len(y)}, użytych {sum(y)}, wystąpień {sum(uzyte.values())}")
for j, nazwa in enumerate(cechy):
    col = [r[j] for r in X]; a = auc(col, y)
    mu = sum(c for c, q in zip(col, y) if q) / max(1, sum(y)); mn = sum(c for c, q in zip(col, y) if not q) / max(1, len(y) - sum(y))
    print(f"   {nazwa}: AUC {a:.3f} | średnia użyte {mu:.3f}, nieużyte {mn:.3f}")
