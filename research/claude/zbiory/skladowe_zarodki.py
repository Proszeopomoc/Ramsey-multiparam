# Claude, 30.12.2026: czy każda zamrożona składowa (klaster lodu) ma zarodek? Składowe = przejścia przez miękkie krawędzie
# między klasami lodu (rdzeń stały w składowej: Rdzen.zamrozona_flip). Zarodek = warunek z Rdzen.Zarodek (tylko więzy groźne).
# Użycie: python skladowe_zarodki.py s t katalog.g6 gwiazdki.txt      (gwiazdki: ./wyb s t katalog.g6 -s, tylko lód)
import sys, collections
import pynauty
s, t, kat, gwp = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]

def g6(line):
    b = [ord(c) - 63 for c in line.strip()]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    A = [0] * n; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i] |= 1 << j; A[j] |= 1 << i
            k += 1
    return n, A

def comp(n, A):
    full = (1 << n) - 1
    return [(full ^ A[i]) & ~(1 << i) for i in range(n)]

def cert(n, A):
    return pynauty.certificate(pynauty.Graph(n, adjacency_dict={i: [j for j in range(n) if A[i] >> j & 1] for i in range(n)}))

def key(n, A):
    return min(cert(n, A), cert(n, comp(n, A))) if s == t else cert(n, A)

def jest_klika(adj, W, k):
    if k <= 0: return True
    w = W
    while w:
        x = w & -w; a = x.bit_length() - 1; w ^= x
        if jest_klika(adj, adj[a] & w, k - 1): return True
    return False

def kliki(adj, W, k):
    if k == 0: yield (); return
    w = W
    while w:
        x = w & -w; a = x.bit_length() - 1; w ^= x
        for r in kliki(adj, adj[a] & w, k - 1): yield (a,) + r

def zarodek(n, A, F):
    full = (1 << n) - 1; wol = [0] * n
    for (u, v) in F: wol[u] |= 1 << v; wol[v] |= 1 << u
    Rr = [A[a] | wol[a] for a in range(n)]
    Bb = [((full ^ A[a]) & ~(1 << a)) | wol[a] for a in range(n)]
    for (u, v) in F:
        for k, kol, adj in ((s, 1, Rr), (t, 0, Bb)):
            for C in kliki(adj, adj[u] & adj[v], k - 2):
                S = (u, v) + C
                for i in range(len(S)):
                    for j in range(i + 1, len(S)):
                        a, b = S[i], S[j]
                        if wol[a] >> b & 1 and (A[a] >> b & 1) == kol: return False
    return True

def miekkie(n, A):
    B = comp(n, A); M = []
    for u in range(n):
        for v in range(u + 1, n):
            if A[u] >> v & 1:
                if not jest_klika(B, B[u] & B[v], t - 2): M.append((u, v))
            elif not jest_klika(A, A[u] & A[v], s - 2): M.append((u, v))
    return M

FR = {}
for l in open(gwp):
    if l.startswith("S "):
        x = l.split(); FR[int(x[1])] = [tuple(map(int, e.split("-"))) for e in x[2:]]
G = {}
for i, l in enumerate(x for x in open(kat) if x.strip()):
    if i in FR: G[i] = g6(l)
ids = sorted(G); K = {}
for i in ids: K.setdefault(key(*G[i]), i)
p = {i: i for i in ids}
def f(x):
    while p[x] != x: p[x] = p[p[x]]; x = p[x]
    return x
poza = 0
for i in ids:
    n, A = G[i]
    j0 = K[key(n, A)]
    if j0 != i: p[f(i)] = f(j0)
    for (u, v) in miekkie(n, A):
        A2 = A[:]; A2[u] ^= 1 << v; A2[v] ^= 1 << u
        j = K.get(key(n, A2))
        if j is None: poza += 1; continue
        p[f(i)] = f(j)
zar = {i: zarodek(*G[i], FR[i]) for i in ids}
S = collections.defaultdict(list)
for i in ids: S[f(i)].append(i)
z_zar = [v for v in S.values() if any(zar[i] for i in v)]
bez = [v for v in S.values() if not any(zar[i] for i in v)]
print(f"rodzina ({s},{t},{G[ids[0]][0] if ids else '?'}): klas lodu {len(ids)}, przejść poza lód {poza}, składowych lodu {len(S)}")
print(f"składowe z zarodkiem: {len(z_zar)} (klas {sum(map(len, z_zar))}) | bez zarodka: {len(bez)} (klas {sum(map(len, bez))})")
print("rozmiary składowych bez zarodka (rozmiar → ile):", dict(sorted(collections.Counter(map(len, bez)).items())[:20]))
print("rozmiary składowych z zarodkiem (rozmiar → ile):", dict(sorted(collections.Counter(map(len, z_zar)).items())[:20]))
print("wolne krawędzie w składowych bez zarodka (k → ile składowych):", dict(sorted(collections.Counter(len(FR[v[0]]) for v in bez).items())))
