# Claude, 30.12.2026: które wierzchołki „trzymają lód”? Wierzchołek v grafu-lodu G jest krytyczny, gdy G − v jest wodą
# (usunięcie v topi cały rdzeń). Porównanie z wierzchołkami krawędzi wolnych (gwiazdek) i z typem deficytu (a, b).
# Użycie: python klucz.py s t katalog.g6 rd.txt     (rd.txt: ./wyb s t katalog.g6 -g -d -s)
import sys, collections
s, t, kat, rdp = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
R = {(3, 3): 6, (3, 4): 9, (4, 3): 9, (3, 5): 14, (5, 3): 14, (3, 6): 18, (6, 3): 18, (3, 7): 23, (7, 3): 23, (2, 7): 7, (2, 8): 8,
     (3, 8): 28, (2, 6): 6, (2, 5): 5, (4, 4): 18, (4, 5): 25, (5, 4): 25, (2, 4): 4, (3, 6): 18, (4, 6): 36, (6, 4): 36, (3, 9): 36}
D = {}; S = {}
for l in open(rdp):
    x = l.split()
    if not x: continue
    if x[0] == "D": D[int(x[1])] = set(map(int, x[3:]))
    if x[0] == "S": S[int(x[1])] = [tuple(map(int, e.split("-"))) for e in x[2:]]
st = collections.Counter(); typ_kr = collections.Counter(); typ_nkr = collections.Counter(); ile = collections.Counter(); N = 0
for i, l in enumerate(x for x in open(kat) if x.strip()):
    if i not in D: continue
    b6 = [ord(c) - 63 for c in l.strip()]; n = b6[0]; bits = []
    for x in b6[1:]: bits += [(x >> (5 - k)) & 1 for k in range(6)]
    deg = [0] * n; k = 0
    for j in range(1, n):
        for a in range(j):
            if bits[k]: deg[a] += 1; deg[j] += 1
            k += 1
    Cr = D[i]; Fv = set(u for e in S.get(i, []) for u in e); N += 1
    ile[len(Cr)] += 1
    st["Cr ⊆ wierzchołki wolnych"] += Cr <= Fv
    st["wierzchołki wolnych ⊆ Cr"] += Fv <= Cr
    st["Cr = wierzchołki wolnych"] += Cr == Fv
    st["Cr ∩ wierzchołki wolnych = ∅"] += not (Cr & Fv)
    for v in range(n):
        a = R[(s - 1, t)] - 1 - deg[v]; b = R[(s, t - 1)] - 1 - (n - 1 - deg[v])
        (typ_kr if v in Cr else typ_nkr)[(a, b)] += 1
print(f"rodzina ({s},{t}): grafów lodu {N}")
print("liczba wierzchołków krytycznych |Cr| → grafów:", dict(sorted(ile.items())))
print("relacja z wierzchołkami krawędzi wolnych:", {k: f"{v}/{N}" for k, v in st.items()})
tk = sum(typ_kr.values()); tn = sum(typ_nkr.values())
print("deficyt (a,b): udział wśród krytycznych | wśród pozostałych:")
for ab in sorted(set(typ_kr) | set(typ_nkr)):
    print(f"   {ab}: {typ_kr[ab] / max(1, tk):.4f} | {typ_nkr[ab] / max(1, tn):.4f}")
