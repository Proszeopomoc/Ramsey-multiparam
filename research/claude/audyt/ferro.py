# Claude, 29.12.2026: „kwarc” dalej: domeny i chiralność w (5,5,42).
# Każdy graf G ma bliźniaka lustrzanego Ḡ (dopełnienie) o przeciwnej polaryzacji d. Skupiska = klasy połączone
# pojedynczymi przełożeniami krawędzi (bez wyjścia z dobrych kolorowań). Pytania: (1) czy w skupisku polaryzacja ma
# jeden znak (domena)? (2) czy G i Ḡ leżą w tym samym skupisku (czy skrętność da się odwrócić drobnymi krokami)?
import sys, numpy as np, pynauty
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n), dtype=np.int64); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def cert(A):
    n = len(A); return pynauty.certificate(pynauty.Graph(n, adjacency_dict={i: list(np.nonzero(A[i])[0]) for i in range(n)}))
def ma_k3(A, S):  # czy w zbiorze S jest trójkąt w A
    S = list(S)
    for a in range(len(S)):
        for b in range(a + 1, len(S)):
            if A[S[a], S[b]]:
                for c in range(b + 1, len(S)):
                    if A[S[a], S[c]] and A[S[b], S[c]]: return True
    return False
def piezo(A):
    n = len(A); B = 1 - A - np.eye(n, dtype=np.int64); C = A @ A + B @ B; iu = np.triu_indices(n, 1); red = A[iu] == 1; c = C[iu]
    return (c[~red].mean() - c[red].mean()) / c.mean()
L = [l.strip() for l in open(sys.argv[1]) if l.strip()]
G = []
for l in L:
    A = g6(l); G.append(A); n = len(A); G.append(1 - A - np.eye(n, dtype=np.int64))
idx = {}; 
for i, A in enumerate(G): idx.setdefault(cert(A), i)
print(f"klas (z dopełnieniami): {len(G)}, różnych certyfikatów: {len(idx)}")
par = list(range(len(G)))
def find(a):
    while par[a] != a: par[a] = par[par[a]]; a = par[a]
    return a
miekkie = 0; poza = 0
for i, A in enumerate(G):
    n = len(A); B = 1 - A - np.eye(n, dtype=np.int64)
    for u in range(n):
        for v in range(u + 1, n):
            if A[u, v]:   # czerwona -> niebieska: nowy niebieski K5 przez uv?
                S = [w for w in range(n) if B[u, w] and B[v, w]]; zle = ma_k3(B, S)
            else:
                S = [w for w in range(n) if A[u, w] and A[v, w]]; zle = ma_k3(A, S)
            if zle: continue
            miekkie += 1; A2 = A.copy(); A2[u, v] = A2[v, u] = 1 - A2[u, v]; c = cert(A2)
            if c in idx: par[find(i)] = find(idx[c])
            else: poza += 1
print(f"miękkich przełożeń: {miekkie}, wychodzących poza katalog: {poza}")
D = [piezo(A) for A in G]
sk = {}
for i in range(len(G)): sk.setdefault(find(i), []).append(i)
print(f"skupisk: {len(sk)}")
for r, mem in sorted(sk.items(), key=lambda x: -len(x[1])):
    znaki = [np.sign(D[i]) for i in mem]; pary = sum(1 for i in mem if find(i ^ 1) == r) // 2
    print(f"  skupisko {len(mem)} klas: d>0 {sum(z > 0 for z in znaki)}, d<0 {sum(z < 0 for z in znaki)}; "
          f"par G/Ḡ w tym samym skupisku: {pary}; śr. d = {np.mean([D[i] for i in mem]):+.4f}")
