# Claude, 29.12.2026: czy kolorowania z pliku (g6) są dobre dla (5,5) i czy leżą w katalogu 328 klas + dopełnienia?
import sys, itertools, pynauty
def adj(g):
    n = ord(g[0]) - 63; bits = []
    for ch in g[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    a = {i: set() for i in range(n)}; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: a[i].add(j); a[j].add(i)
            k += 1
    return n, a
def cert(n, a): return pynauty.certificate(pynauty.Graph(n, adjacency_dict={i: sorted(a[i]) for i in range(n)}))
def dop(n, a): return {i: {j for j in range(n) if j != i and j not in a[i]} for i in range(n)}
def ma_k5(n, a):
    for v in range(n):
        N = sorted(u for u in a[v] if u > v)
        for c in itertools.combinations(N, 4):
            if all(c[j] in a[c[i]] for i in range(4) for j in range(i + 1, 4)): return True
    return False
kat = set()
for l in open(sys.argv[1]):
    l = l.strip()
    if l: n, a = adj(l); kat.add(cert(n, a)); kat.add(cert(n, dop(n, a)))
nowe = 0; ile = 0; widziane = set()
for l in open(sys.argv[2]):
    l = l.strip()
    if not l: continue
    n, a = adj(l); c = cert(n, a)
    if c in widziane: continue
    widziane.add(c); ile += 1
    dobre = not ma_k5(n, a) and not ma_k5(n, dop(n, a))
    if not dobre: print("NIEDOBRE (błąd programu?)", l); continue
    if c not in kat: nowe += 1; print("NOWY GRAF SPOZA KATALOGU:", l)
print(f"różnych dobrych kolorowań osiągniętych: {ile}, spoza katalogu: {nowe}")
