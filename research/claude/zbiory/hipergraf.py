# Claude, 30.12.2026: punkt 4 planu — hipergraf konfliktów H dla klastrów (5,5,42) i sprawdzenie warunku zarodka z Rdzen.lean.
# Dla klasy y: krawędzie wolne = gwiazdki wybielania (plik ./wyb -s). Więz (piątka S, kolor kol) jest groźny, gdy wszystkie jego
# krawędzie niewolne mają kolor kol; zarodek: w każdym groźnym więzie wolne krawędzie mają kolor ≠ kol (Rdzen.Zarodek).
# Krawędź konfliktu groźnego więzu = jego krawędzie wolne. Twierdzenie A2: dobre zmiany = zbiory niezależne H.
# Sprawdzamy: (1) które klasy są zarodkami, (2) |Ind(H)| = liczba dobrych podzbiorów policzona wprost, (3) kształt H.
# Użycie: python hipergraf.py s t katalog.g6 gwiazdki.txt
import sys, itertools, collections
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

G = [g6(l) for l in open(kat) if l.strip()]
FR = {}
for l in open(gwp):
    if l.startswith("S "):
        x = l.split(); FR[int(x[1])] = [tuple(map(int, e.split("-"))) for e in x[2:]]

def kolor(A, u, v): return A[u] >> v & 1      # 1 = czerwona

def kliki(adj, W, k):
    """Wszystkie kliki rozmiaru k w W (bitmaski)."""
    if k == 0: yield (); return
    w = W
    while w:
        x = w & -w; a = x.bit_length() - 1; w ^= x
        for r in kliki(adj, adj[a] & w, k - 1): yield (a,) + r

def wiezy_grozne(n, A, F):
    """Groźne więzy z co najmniej jedną krawędzią wolną: wszystkie krawędzie niewolne mają kolor zakazany.
    Szukamy klik w grafie (krawędzie koloru kol) ∪ (krawędzie wolne)."""
    full = (1 << n) - 1; wol = [0] * n
    for (u, v) in F: wol[u] |= 1 << v; wol[v] |= 1 << u
    Rr = [A[a] | wol[a] for a in range(n)]
    Bb = [((full ^ A[a]) & ~(1 << a)) | wol[a] for a in range(n)]
    wyn = set()
    for (u, v) in F:
        for k, kol, adj in ((s, 1, Rr), (t, 0, Bb)):
            for C in kliki(adj, adj[u] & adj[v], k - 2):
                wyn.add((tuple(sorted((u, v) + C)), kol))
    return wyn

def dobre_wprost(n, A, F):
    """Liczba podzbiorów X wolnych krawędzi, po których zmianie nie powstaje jednobarwna K_s/K_t zawierająca zmienioną krawędź."""
    ile = 0
    for mask in range(1 << len(F)):
        B = A[:]
        for i, (u, v) in enumerate(F):
            if mask >> i & 1: B[u] ^= 1 << v; B[v] ^= 1 << u
        full = (1 << n) - 1; ok = True
        for i, (u, v) in enumerate(F):
            if not mask >> i & 1: continue
            if B[u] >> v & 1:
                W = B[u] & B[v]; k = s - 2; M = B
            else:
                Bb = [(full ^ B[a]) & ~(1 << a) for a in range(n)]; W = Bb[u] & Bb[v]; k = t - 2; M = Bb
            def kl(W, k):
                if k == 0: return True
                while W:
                    x = W & -W; a = x.bit_length() - 1; W ^= x
                    if kl(M[a] & W, k - 1): return True
                return False
            if kl(W, k): ok = False; break
        ile += ok
    return ile

znaki = collections.Counter(); rozm = collections.Counter(); podsum = collections.Counter(); ksztalty = collections.Counter(); zgodne = 0; razem = 0
CAP = 14; LIMIT = int(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 9
woda = za_duzo = 0
for i, (n, A) in enumerate(G):
    if i not in FR: woda += 1; continue
    F = FR[i]; idx = {e: j for j, e in enumerate(F)}
    if len(F) > CAP: za_duzo += 1; continue
    if razem >= LIMIT: break
    W = wiezy_grozne(n, A, F)
    zarodek = True; H = set()
    for S, kol in W:
        wol = [e for e in itertools.combinations(S, 2) if e in idx]
        if any(kolor(A, a, b) == kol for a, b in wol): zarodek = False
        H.add(frozenset(idx[e] for e in wol))
    Hmin = [h for h in H if not any(g < h for g in H)]
    ind = sum(1 for mask in range(1 << len(F)) if not any(all(mask >> j & 1 for j in h) for h in Hmin))
    razem += 1
    if zarodek:
        d = dobre_wprost(n, A, F); zgodne += (d == ind)
        ks = tuple(sorted(len(h) for h in Hmin)); rozm.update(len(h) for h in Hmin)
        ksztalty[(len(F), ks)] += 1
        if len(sys.argv) <= 6: print(f"klasa {i}: zarodek, wolnych {len(F)}, krawędzie konfliktu H (rozmiary) {list(ks)}, |Ind(H)| = {ind}, "
              f"dobrych podzbiorów wprost = {d}, H = {sorted(sorted(h) for h in Hmin)}")
    else:
        zn = collections.Counter()
        for S, kol in W:
            wol = [e for e in itertools.combinations(S, 2) if e in idx]
            neg = sum(1 for a, b in wol if kolor(A, a, b) == kol); zn[(len(wol) - neg, neg)] += 1
        znaki.update(zn.keys())
    podsum[(len(F), zarodek)] += 1
print(f"pominięte: woda {woda}, lód z wolnymi > {CAP}: {za_duzo}")
print(f"klas lodu zbadanych {razem}; (wolnych, zarodek?) → liczba: {dict(sorted(podsum.items()))}")
print(f"zarodki: |Ind(H)| = liczba dobrych podzbiorów wprost w {zgodne} z {sum(v for (k, z), v in podsum.items() if z)}")
print("kształty H zarodków (wolnych, rozmiary krawędzi konfliktu) → ile:", dict(ksztalty))
print("rozmiary krawędzi konfliktu w zarodkach (rozmiar → ile):", dict(sorted(rozm.items())))
print("niezarodki: typy groźnych więzów (wolne krawędzie do zmiany, wolne już w kolorze zakazanym) → w ilu klasach:", dict(sorted(znaki.items())))
