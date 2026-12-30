# Claude, 31.12.2026: krotność podtrzymań rdzenia. Dla krawędzi zamrożonej e = uv: ile zbiorów zakazanych ją wymusza wewnątrz
# rdzenia (wszystkie pozostałe krawędzie zbioru zamrożone i w kolorze zakazanym) — czyli ile niezależnych „powodów” trzyma e.
# Odporny lód powinien mieć wysoką krotność. Użycie: python krotnosc.py s t katalog.g6 gwiazdki.txt [limit]
import sys, collections
s, t, kat, gwp = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
LIM = int(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 9

def g6(line):
    b = [ord(c) - 63 for c in line.strip()]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    A = [0] * n; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i] |= 1 << j; A[j] |= 1 << i
            k += 1
    return n, A

def ile_klik(adj, W, k):
    if k == 0: return 1
    c = 0; w = W
    while w:
        x = w & -w; a = x.bit_length() - 1; w ^= x
        c += ile_klik(adj, adj[a] & w, k - 1)
    return c

FR = {}
for l in open(gwp):
    if l.startswith("S "):
        x = l.split(); FR[int(x[1])] = [tuple(map(int, e.split("-"))) for e in x[2:]]
hist = collections.Counter(); mins = collections.Counter(); sr = []; N = 0
for i, l in enumerate(x for x in open(kat) if x.strip()):
    if i not in FR: continue
    if N >= LIM: break
    n, A = g6(l); full = (1 << n) - 1
    wol = [0] * n
    for (u, v) in FR[i]: wol[u] |= 1 << v; wol[v] |= 1 << u
    Rz = [A[a] & ~wol[a] for a in range(n)]                       # czerwone zamrożone
    Bz = [((full ^ A[a]) & ~(1 << a)) & ~wol[a] for a in range(n)]  # niebieskie zamrożone
    mn = 10 ** 9; tot = 0; ne = 0
    for u in range(n):
        for v in range(u + 1, n):
            if wol[u] >> v & 1: continue
            # czerwona e wymuszona przez niebieską K_t (e jedyna czerwona), niebieska przez czerwoną K_s
            k = ile_klik(Bz, Bz[u] & Bz[v], t - 2) if A[u] >> v & 1 else ile_klik(Rz, Rz[u] & Rz[v], s - 2)
            hist[min(k, 50)] += 1; mn = min(mn, k); tot += k; ne += 1
    mins[mn] += 1; sr.append(tot / ne); N += 1
print(f"rodzina ({s},{t}): grafów lodu {N}")
print("krotność podtrzymania krawędzi zamrożonej (krotność → krawędzi; 50 = ≥ 50):", dict(sorted(hist.items())))
print("najmniejsza krotność w grafie → grafów:", dict(sorted(mins.items())))
print(f"średnia krotność w grafie: min {min(sr):.2f}, średnio {sum(sr) / len(sr):.2f}, max {max(sr):.2f}")
