# Claude, 29.12.2026: kalibracja na znanych (5,5,42): rozkład x_e (jednobarwne trójkąty przez krawędź w jej kolorze =
# rozmiar wspólnego sąsiedztwa w tym kolorze), ile krawędzi ma x_e ≥ 10 i ile z nich ma wnętrze bez wzorca I (dwa wyjątki).
import sys, itertools, collections, numpy as np
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n), dtype=np.int8); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def wzorzec(M, W):   # W: lista wierzchołków; M: macierz koloru wnętrza (graf bez trójkąta w W)
    W = list(W); S5 = [S for S in itertools.combinations(W, 5) if all(sum(M[a, b] for b in S) == 2 for a in S)]
    return any(sum(M[w, s] for s in S) == 1 for S in S5 for w in W if w not in S)
H = collections.Counter(); duze = bez = 0; T = []
for l in open(sys.argv[1]):
    if not l.strip(): continue
    A = g6(l.strip()); n = len(A); B = 1 - A - np.eye(n, dtype=np.int8); Tsum = 0
    for u in range(n):
        for v in range(u + 1, n):
            M = A if A[u, v] else B
            W = [w for w in range(n) if M[u, w] and M[v, w]]; x = len(W); H[x] += 1; Tsum += x
            if x >= 10:
                duze += 1
                if not wzorzec(M, W): bez += 1
    T.append(Tsum // 3)
print("rozkład x_e po wszystkich grafach:", dict(sorted(H.items())))
print(f"krawędzi z x_e>=10: {duze}, z tego bez wzorca I (wyjątki): {bez}; trójkąty jednobarwne: min {min(T)}, max {max(T)}; grafów {len(T)}")
print(f"na graf średnio {duze/len(T):.1f} krawędzi z x_e>=10 (dla 43 wymagane >= 114)")
