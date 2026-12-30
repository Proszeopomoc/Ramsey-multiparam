# Claude, 31.12.2026: dane do Lean `Lokalna656` — pełność lokalna wokół 6 zarodków (5,5,42).
# Dla każdego zarodka (klasa z r55ext/kat.txt, zarodek w sensie Rdzen.Zarodek, po jednym na składową) i każdego podzbioru X
# jego krawędzi wolnych (gwiazdki wybielania): albo świadek jednobarwnej K5 po zmianie X, albo izomorfizm z grafem katalogu
# (p: wierzchołek katalogu → wierzchołek kolorowania). Lean sprawdza każdy wiersz sam (`native_decide`).
# Użycie: python gen.py ../r55ext/kat.txt gwiazdki.txt > dane.txt   (gwiazdki: ./wyb 5 5 kat.txt -s)
import sys, itertools
import pynauty
kat = [l.strip() for l in open(sys.argv[1]) if l.strip()]
FR = {}
for l in open(sys.argv[2]):
    if l.startswith("S "):
        x = l.split(); FR[int(x[1])] = [tuple(map(int, e.split("-"))) for e in x[2:]]

def g6(line):
    b = [ord(c) - 63 for c in line]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    A = [0] * n; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i] |= 1 << j; A[j] |= 1 << i
            k += 1
    return n, A

def graf(n, A): return pynauty.Graph(n, adjacency_dict={i: [j for j in range(n) if A[i] >> j & 1] for i in range(n)})
CERT = {}
for m, l in enumerate(kat):
    n, A = g6(l); CERT.setdefault(pynauty.certificate(graf(n, A)), m)

def mono5(n, A, F, X):
    """Świadek jednobarwnej K5 w kolorowaniu po zmianie X (zawsze zawiera zmienioną krawędź, bo baza jest dobra)."""
    B = A[:]
    for (u, v), x in zip(F, X):
        if x: B[u] ^= 1 << v; B[v] ^= 1 << u
    full = (1 << n) - 1; Bb = [(full ^ B[i]) & ~(1 << i) for i in range(n)]
    for (u, v), x in zip(F, X):
        if not x: continue
        M, kol = (B, 1) if B[u] >> v & 1 else (Bb, 0)
        W = M[u] & M[v]
        for C in itertools.combinations([w for w in range(n) if W >> w & 1], 3):
            if all(M[a] >> b & 1 for a, b in itertools.combinations(C, 2)): return sorted((u, v) + C), kol
    return None

def kliki_ok(n, A):  # czy brak jednobarwnej K5 (pełne sprawdzenie, tylko dla trafionych dobrych)
    full = (1 << n) - 1
    for M in (A, [(full ^ A[i]) & ~(1 << i) for i in range(n)]):
        def rek(W, k):
            if k == 0: return True
            w = W
            while w:
                x = w & -w; a = x.bit_length() - 1; w ^= x
                if rek(M[a] & w, k - 1): return True
            return False
        if rek(full, 5): return False
    return True

def zarodek(n, A, F):
    full = (1 << n) - 1; wol = [0] * n
    for (u, v) in F: wol[u] |= 1 << v; wol[v] |= 1 << u
    Rr = [A[a] | wol[a] for a in range(n)]; Bb = [((full ^ A[a]) & ~(1 << a)) | wol[a] for a in range(n)]
    for (u, v) in F:
        for kol, adj in ((1, Rr), (0, Bb)):
            W = adj[u] & adj[v]
            for C in itertools.combinations([w for w in range(n) if W >> w & 1], 3):
                if not all(adj[a] >> b & 1 for a, b in itertools.combinations(C, 2)): continue
                S = (u, v) + C
                for a, b in itertools.combinations(S, 2):
                    if wol[a] >> b & 1 and (A[a] >> b & 1) == kol: return False
    return True

# po jednym zarodku na składową: kostki zarodków łączymy w składowe (wspólne klasy), z każdej bierzemy zarodek o największej kostce
kostka = {}
for i in range(328):
    n, A = g6(kat[i]); F = FR[i]
    if not zarodek(n, A, F): continue
    klasy = set()
    for X in itertools.product([0, 1], repeat=len(F)):
        if mono5(n, A, F, X) is None:
            B = A[:]
            for (u, v), x in zip(F, X):
                if x: B[u] ^= 1 << v; B[v] ^= 1 << u
            m = CERT[pynauty.certificate(graf(n, B))]; klasy.add(m % 328)
    kostka[i] = klasy
grupy = []
for i, K in kostka.items():
    for g in grupy:
        if g[0] & K: g[0] |= K; g[1].append(i); break
    else: grupy.append([set(K), [i]])
zm = True
while zm:
    zm = False
    for a in range(len(grupy)):
        for b in range(a + 1, len(grupy)):
            if grupy[a][0] & grupy[b][0]:
                grupy[a][0] |= grupy[b][0]; grupy[a][1] += grupy[b][1]; del grupy[b]; zm = True; break
        if zm: break
seeds = []
for K, ids in grupy:
    best = max(ids, key=lambda i: (len(kostka[i]), -i)); assert kostka[best] == K, (len(kostka[best]), len(K)); seeds.append(best)
seeds.sort()
assert len(seeds) == 6 and sum(len(kostka[i]) for i in seeds) == 328, seeds
for s, i in enumerate(seeds):
    n, A = g6(kat[i]); F = FR[i]
    print(f"S {s} {i} " + " ".join(f"{u}-{v}" for u, v in F))
    for X in itertools.product([0, 1], repeat=len(F)):
        bits = "".join(map(str, X))
        w = mono5(n, A, F, X)
        if w is not None:
            print(f"X {s} {bits} Z {w[1]} " + " ".join(map(str, w[0]))); continue
        B = A[:]
        for (u, v), x in zip(F, X):
            if x: B[u] ^= 1 << v; B[v] ^= 1 << u
        assert kliki_ok(n, B)
        g = graf(n, B); c = pynauty.certificate(g); m = CERT[c]
        lab1 = pynauty.canon_label(g); n2, A2 = g6(kat[m]); lab2 = pynauty.canon_label(graf(n2, A2))
        p = [0] * n
        for pos in range(n): p[lab2[pos]] = lab1[pos]
        assert all((B[p[a]] >> p[b] & 1) == (A2[a] >> b & 1) for a in range(n) for b in range(n) if a != b)
        print(f"X {s} {bits} I {m} " + " ".join(map(str, p)))
