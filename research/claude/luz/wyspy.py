# Claude, 30.12.2026: wyspy katalogu (5,5,42).
# 1) graf nakładania na K41 (klasy mają wspólne indukowane K41, z dokładnością do zamiany kolorów) -> składowe
#    (sprawdzenie wyniku Pangarića: 1269 krawędzi, składowe 280 i 48);
# 2) graf przejść przez jedną zmianę krawędzi (miękkie krawędzie) -> czy łączy wyspy, czy daje graf spoza katalogu;
# 3) automorfizmy i luz w każdej wyspie.
# Użycie: python wyspy.py data/r55_42some.g6
import sys, collections
import pynauty

def g6(line):
    b = [ord(c) - 63 for c in line.strip()]
    n = b[0]; bits = []
    for x in b[1:]:
        bits += [(x >> (5 - i)) & 1 for i in range(6)]
    A = [0] * n; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i] |= 1 << j; A[j] |= 1 << i
            k += 1
    return n, A

def cert(n, A):
    g = pynauty.Graph(n, adjacency_dict={i: [j for j in range(n) if A[i] >> j & 1] for i in range(n)})
    return pynauty.certificate(g)

def comp(n, A):
    full = (1 << n) - 1
    return [(full ^ A[i]) & ~(1 << i) for i in range(n)]

def key(n, A):  # klasa z dokładnością do zamiany kolorów
    return min(cert(n, A), cert(n, comp(n, A)))

def sub(n, A, v):  # usuń wierzchołek v
    idx = [i for i in range(n) if i != v]; B = []
    for i in idx:
        r = 0
        for a, j in enumerate(idx):
            if A[i] >> j & 1: r |= 1 << a
        B.append(r)
    return n - 1, B

def ma_trojkat(A, W):
    w = W
    while w:
        x = w & -w; i = x.bit_length() - 1; w ^= x
        X = A[i] & W
        y = X
        while y:
            z = y & -y; j = z.bit_length() - 1; y ^= z
            if A[j] & X: return True
    return False

G = [g6(l) for l in open(sys.argv[1]) if l.strip()]
N = len(G); print("klas:", N)
K = {}
for c, (n, A) in enumerate(G): K[key(n, A)] = c
aut = []
for n, A in G:
    g = pynauty.Graph(n, adjacency_dict={i: [j for j in range(n) if A[i] >> j & 1] for i in range(n)})
    aut.append(int(round(pynauty.autgrp(g)[1])))

# 1) nakładanie K41
podg = collections.defaultdict(set)
for c, (n, A) in enumerate(G):
    for v in range(n):
        m, B = sub(n, A, v); podg[key(m, B)].add(c)
E41 = set()
for s in podg.values():
    s = sorted(s)
    for a in range(len(s)):
        for b in range(a + 1, len(s)): E41.add((s[a], s[b]))

def skladowe(E):
    p = list(range(N))
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in E: p[f(a)] = f(b)
    S = collections.defaultdict(list)
    for c in range(N): S[f(c)].append(c)
    return sorted(S.values(), key=len, reverse=True)

W41 = skladowe(E41)
print("K41: krawędzi", len(E41), "składowe", [len(s) for s in W41])
wyspa = {}
for k, s in enumerate(W41):
    for c in s: wyspa[c] = k

# 2) przejścia przez jedną zmianę krawędzi
Ef = collections.Counter(); nowe = 0; luz = [0] * N; petle = 0
for c, (n, A) in enumerate(G):
    B = comp(n, A)
    for u in range(n):
        for v in range(u + 1, n):
            if A[u] >> v & 1:   # czerwona -> niebieska
                if ma_trojkat(B, B[u] & B[v]): continue
            else:
                if ma_trojkat(A, A[u] & A[v]): continue
            luz[c] += 1
            A2 = A[:]; A2[u] ^= 1 << v; A2[v] ^= 1 << u
            k = key(n, A2)
            if k not in K: nowe += 1; print("NOWY GRAF spoza katalogu z klasy", c, "krawędź", u, v); continue
            d = K[k]
            if d == c: petle += 1
            else: Ef[tuple(sorted((c, d)))] += 1
print("miękkich krawędzi razem", sum(luz), "| nowe grafy:", nowe, "| przejścia w tę samą klasę:", petle)
Wf = skladowe(Ef)
print("przejścia: par klas", len(Ef), "składowe", [len(s) for s in Wf][:20], "liczba składowych", len(Wf))
miedzy = [e for e in Ef if wyspa[e[0]] != wyspa[e[1]]]
print("przejścia między wyspami K41:", len(miedzy), miedzy[:10])
izol = [c for c in range(N) if all(c not in e for e in Ef)]
print("klasy bez przejść do innej klasy:", len(izol))

# 3) wyspy: automorfizmy i luz
for k, s in enumerate(W41):
    A_ = collections.Counter(aut[c] for c in s); L_ = collections.Counter(luz[c] for c in s)
    print(f"wyspa {k}: klas {len(s)} | |Aut|: {dict(sorted(A_.items()))} | luz L1: {dict(sorted(L_.items()))}")
print("skład składowych przejść względem wysp:")
for s in Wf:
    if len(s) > 1: print(len(s), dict(collections.Counter(wyspa[c] for c in s)))
print("wyspa każdej klasy (indeks w pliku):", "".join(str(wyspa[c]) for c in range(N)))
