# Claude, 30.12.2026: „kryształ wewnątrz szkła” (pomysł M. Machury: każde R ma prawa z budowy wewnętrznej).
# Dla każdej krawędzi uv grafu (5,5,42): x = rozmiar wspólnego sąsiedztwa W w kolorze uv; W w tym kolorze jest grafem (3,5)
# (bez trójkąta, α ≤ 4). Typ W = klasa izomorfizmu (pynauty); dla x = 13 jedyna klasa to kryształ C13(1,5).
# Łączymy z eskalacją krawędzi (wiersze "E g u v k" z eskalacja.c -e; k = K+1 oznacza > K).
import sys, collections, numpy as np, pynauty
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n), dtype=np.int8); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
G = [g6(l.strip()) for l in open(sys.argv[1]) if l.strip()]
K = int(sys.argv[3])
E = {}
for l in open(sys.argv[2]):
    if l.startswith('E '):
        _, g, u, v, k = l.split(); E[(int(g), int(u), int(v))] = int(k)
klasy = {}; S = collections.defaultdict(list); P = collections.defaultdict(list)
for (g, u, v), k in E.items():
    A = G[g]; n = len(A); M = A if A[u, v] else 1 - A - np.eye(n, dtype=np.int8)
    W = [w for w in range(n) if w not in (u, v) and M[u, w] and M[v, w]]
    O = 1 - M - np.eye(n, dtype=np.int8); xo = sum(1 for w in range(n) if w not in (u, v) and O[u, w] and O[v, w])
    P[(len(W), xo)].append(k)
    sub = {i: [j for j in range(len(W)) if M[W[i], W[j]]] for i in range(len(W))}
    c = pynauty.certificate(pynauty.Graph(len(W), adjacency_dict=sub)) if W else b''
    key = (len(W), c); klasy.setdefault(key, len([q for q in klasy if q[0] == len(W)]))
    S[(len(W), klasy[key])].append(k)
print(f"krawędzi {len(E)}, grafów {len(set(g for g, _, _ in E))}, K = {K} (wartość {K+1} = '>K')")
print("x | klasa W | krawędzi | miękkich (k=0) | średnia k (k≤K) | udział k > K   (tylko x ≥ 12: kryształ i prawie-kryształy)")
for (x, kl) in sorted(q for q in S if q[0] >= 12):
    L = np.array(S[(x, kl)]); small = L[L <= K]
    print(f"{x:2d} | {kl:3d} | {len(L):7d} | {np.mean(L == 0):.4f} | {small.mean() if len(small) else float('nan'):.2f} | {np.mean(L > K):.4f}")
for x in sorted(set(q[0] for q in S)):
    L = np.concatenate([np.array(S[q]) for q in S if q[0] == x])
    print(f"RAZEM x={x}: krawędzi {len(L)}, miękkich {np.mean(L == 0):.4f}, k>K {np.mean(L > K):.4f}")
print("x_ten_sam_kolor x_przeciwny | krawędzi | miękkich | k≤2 | k>K")
for q in sorted(P):
    L = np.array(P[q])
    if len(L) >= 20: print(f"{q[0]:2d} {q[1]:2d} | {len(L):7d} | {np.mean(L == 0):.4f} | {np.mean(L <= 2):.4f} | {np.mean(L > K):.4f}")
