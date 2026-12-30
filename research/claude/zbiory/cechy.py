# Claude, 31.12.2026: punkt 3 — szukanie cechy P, którą ma KAŻDY graf brzegowy w rodzinach o pewnym R.
# Cechy z deficytów (a, b) wierzchołków, luzu i fazy. Wypisuje udział grafów z każdą cechą; cecha z udziałem 1 we wszystkich
# rodzinach jest kandydatem na prawo (do dowodzenia), a nie wnioskiem.
# Użycie: python cechy.py s t katalog.g6 rd.txt      (rd.txt: ./wyb s t katalog.g6 -g)
import sys, collections
s, t, kat, rdp = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
R = {(2, k): k for k in range(2, 12)}
R.update({(3, 3): 6, (3, 4): 9, (4, 3): 9, (3, 5): 14, (5, 3): 14, (3, 6): 18, (6, 3): 18, (3, 7): 23, (7, 3): 23,
          (3, 8): 28, (8, 3): 28, (4, 4): 18, (4, 5): 25, (5, 4): 25})
gw = {}
for l in open(rdp):
    if l.startswith("G "): _, i, L1, g = l.split(); gw[int(i)] = (int(L1), int(g))
licz = collections.Counter(); N = 0
for i, l in enumerate(x for x in open(kat) if x.strip()):
    b6 = [ord(c) - 63 for c in l.strip()]; n = b6[0]; bits = []
    for x in b6[1:]: bits += [(x >> (5 - k)) & 1 for k in range(6)]
    deg = [0] * n; k = 0
    for j in range(1, n):
        for a in range(j):
            if bits[k]: deg[a] += 1; deg[j] += 1
            k += 1
    ab = [(R[(s - 1, t)] - 1 - d, R[(s, t - 1)] - 1 - (n - 1 - d)) for d in deg]
    c = ab[0][0] + ab[0][1]; L1, g = gw[i]; m = n * (n - 1) // 2
    cechy = {
        "jest wierzchołek z a = 0": any(a == 0 for a, b in ab),
        "jest wierzchołek z b = 0": any(b == 0 for a, b in ab),
        "jest wierzchołek z a ≤ c/2 i b ≤ c/2 (zrównoważony)": any(2 * a <= c and 2 * b <= c for a, b in ab),
        "co najmniej 2 typy (a,b)": len(set(ab)) >= 2,
        "co najwyżej 3 typy (a,b)": len(set(ab)) <= 3,
        "rozpiętość a ≤ 2": max(a for a, b in ab) - min(a for a, b in ab) <= 2,
        "rozpiętość a ≤ 3": max(a for a, b in ab) - min(a for a, b in ab) <= 3,
        "luz L1 ≥ 1": L1 >= 1,
        "woda": g == m,
        "lód": g < m,
    }
    for kk, v in cechy.items(): licz[kk] += v
    N += 1
print(f"rodzina ({s},{t},{n}), c = {c}: grafów {N}")
for kk in licz: print(f"   {kk}: {licz[kk] / N:.4f}" + ("   ← KAŻDY GRAF" if licz[kk] == N else ""))
for kk in ["jest wierzchołek z a = 0", "jest wierzchołek z b = 0", "jest wierzchołek z a ≤ c/2 i b ≤ c/2 (zrównoważony)", "co najmniej 2 typy (a,b)",
           "co najwyżej 3 typy (a,b)", "rozpiętość a ≤ 2", "rozpiętość a ≤ 3", "luz L1 ≥ 1", "woda", "lód"]:
    if kk not in licz: print(f"   {kk}: 0.0000")
