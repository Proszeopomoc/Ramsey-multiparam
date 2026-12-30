# Claude, 30.12.2026: składowe przejść przez miękkie krawędzie i test „hiperkostek” w rodzinach Ramseya (s,t,n).
# Pytanie użytkownika: (5,5,42) ma składowe 128 = 2^7, 96, 48, 40, 12, 4, a ładunek c(5,5) = 7 przy R = 43.
# Czy w innych rodzinach rozmiary składowych wiążą się z ładunkiem c(s,t) = R(s-1,t) + R(s,t-1) - R(s,t)?
# Użycie: python kostki.py s t plik.g6[.gz] c   (c = ładunek do porównania, tylko do wydruku)
import sys, gzip, collections, math
import pynauty

s, t, plik, c = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
CAP = 14  # pełny test kostki tylko dla L1 <= CAP

def g6(line):
    b = [ord(ch) - 63 for ch in line.strip()]
    n = b[0]; bits = []
    for x in b[1:]:
        bits += [(x >> (5 - i)) & 1 for i in range(6)]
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

def klika(A, W, k):  # czy W zawiera klikę rozmiaru k w grafie A
    if k <= 0: return True
    if bin(W).count("1") < k: return False
    w = W
    while w:
        x = w & -w; i = x.bit_length() - 1; w ^= x
        if klika(A, A[i] & w, k - 1): return True
    return False

def dobra_krawedz(n, A, B, u, v):  # krawędź uv nie leży w jednobarwnej klice zakazanej (A czerwone: K_s, B niebieskie: K_t)
    if A[u] >> v & 1: return not klika(A, A[u] & A[v], s - 2)
    return not klika(B, B[u] & B[v], t - 2)

def miekkie(n, A):  # krawędź jest miękka, gdy po zmianie koloru nie leży w zakazanej klice (sąsiedztwa bez u, v się nie zmieniają)
    B = comp(n, A); M = []
    for u in range(n):
        for v in range(u + 1, n):
            if A[u] >> v & 1:
                if not klika(B, B[u] & B[v], t - 2): M.append((u, v))
            elif not klika(A, A[u] & A[v], s - 2): M.append((u, v))
    return M

op = gzip.open if plik.endswith(".gz") else open
G = [g6(l) for l in op(plik, "rt") if l.strip()]
N = len(G)
K = {}
for i, (n, A) in enumerate(G): K.setdefault(key(n, A), i)
print(f"rodzina ({s},{t},{G[0][0]}), ładunek c = {c}: klas {N} (różnych kluczy {len(K)})")

E = set(); L1 = [0] * N; nowe = 0; petle = 0
kost = collections.Counter(); pary_wspolne = 0; pary = 0; zasieg_ok = 0; zasieg_test = 0
soft = []
for i, (n, A) in enumerate(G):
    M = miekkie(n, A); L1[i] = len(M); soft.append(M)
    for (u, v) in M:
        A2 = A[:]; A2[u] ^= 1 << v; A2[v] ^= 1 << u
        k = key(n, A2)
        if k not in K: nowe += 1; continue
        j = K[k]
        if j == i: petle += 1
        else: E.add((min(i, j), max(i, j)))
    for a in range(len(M)):
        for b in range(a + 1, len(M)):
            pary += 1
            if set(M[a]) & set(M[b]): pary_wspolne += 1

p = list(range(N))
def f(x):
    while p[x] != x: p[x] = p[p[x]]; x = p[x]
    return x
for a, b in E: p[f(a)] = f(b)
S = collections.defaultdict(list)
for i in range(N): S[f(i)].append(i)
roz = sorted((len(v) for v in S.values()), reverse=True)
hist = collections.Counter(roz)
g = 0
for r in roz: g = math.gcd(g, r)
print(f"miękkich krawędzi {sum(L1)} | nowe grafy (spoza pliku) {nowe} | przejścia w tę samą klasę {petle} | par klas {len(E)}")
print(f"składowych {len(roz)} | największa {roz[0]} | NWD rozmiarów {g} | rozmiary (rozmiar: ile) {dict(sorted(hist.items(), reverse=True)[:25])}")
print(f"składowe będące potęgą 2: {sum(v for r, v in hist.items() if r & (r - 1) == 0)} z {len(roz)}; log2 największej = {math.log2(roz[0]):.3f}")
print(f"pary miękkich krawędzi w jednym grafie: {pary}, ze wspólnym wierzchołkiem: {pary_wspolne}")

# test kostki: czy każdy podzbiór miękkich krawędzi grafu można przełączyć naraz (dla grafów z niepustą składową)
pelne = 0; testowane = 0; dobrych_frac = []
for i, (n, A) in enumerate(G):
    M = soft[i]
    if not M or len(M) > CAP: continue
    if testowane >= 20000: break
    testowane += 1; ile = 0
    for mask in range(1, 1 << len(M)):
        A2 = A[:]
        for b, (u, v) in enumerate(M):
            if mask >> b & 1: A2[u] ^= 1 << v; A2[v] ^= 1 << u
        B2 = comp(n, A2)
        if all(dobra_krawedz(n, A2, B2, u, v) for b, (u, v) in enumerate(M) if mask >> b & 1): ile += 1
    dobrych_frac.append((ile + 1) / (1 << len(M)))
    if ile + 1 == 1 << len(M): pelne += 1
print(f"test kostki: grafów {testowane} (L1 ≤ {CAP}); pełna kostka 2^L1: {pelne}; średni udział dobrych podzbiorów "
      f"{(sum(dobrych_frac) / len(dobrych_frac)) if dobrych_frac else float('nan'):.4f}")
print("rozkład L1:", dict(sorted(collections.Counter(L1).items())))
