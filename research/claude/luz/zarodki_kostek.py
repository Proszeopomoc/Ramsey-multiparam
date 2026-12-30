# Claude, 30.12.2026: czy składowe przejść (5,5,42) to pojedyncze kostki?
# Dla każdego grafu: zbiór klas osiąganych przez przełączenie dowolnego dobrego podzbioru jego miękkich krawędzi („jego kostka”).
# Dla każdej składowej: czy jedna kostka pokrywa całą składową; ile zarodków trzeba (zachłannie), żeby pokryć składową.
# Użycie: python zarodki_kostek.py data/r55_42some.g6
import sys, collections
sys.argv = [sys.argv[0], "5", "5", sys.argv[1], "7?"]
src = open(__file__.replace("zarodki_kostek.py", "kostki.py")).read()
src = src[:src.index("op = gzip")]          # tylko funkcje z kostki.py
exec(src)

G = [g6(l) for l in open(plik) if l.strip()]
N = len(G); K = {key(n, A): i for i, (n, A) in enumerate(G)}
soft = [miekkie(n, A) for n, A in G]

def kostka(i):
    n, A = G[i]; M = soft[i]; zas = set(); dobre = 0
    for mask in range(1 << len(M)):
        A2 = A[:]
        for b, (u, v) in enumerate(M):
            if mask >> b & 1: A2[u] ^= 1 << v; A2[v] ^= 1 << u
        B2 = comp(n, A2)
        if all(dobra_krawedz(n, A2, B2, u, v) for b, (u, v) in enumerate(M) if mask >> b & 1):
            dobre += 1; k = key(n, A2)
            zas.add(K.get(k, -1))
    return zas, dobre

Z = [kostka(i) for i in range(N)]
nowe = sum(1 for z, _ in Z if -1 in z)
print("grafów, których kostka wychodzi poza katalog:", nowe)

# składowe przejść jak w kostki.py
p = list(range(N))
def f(x):
    while p[x] != x: p[x] = p[p[x]]; x = p[x]
    return x
for i in range(N):
    for j in Z[i][0]:
        if j >= 0: p[f(i)] = f(j)
S = collections.defaultdict(list)
for i in range(N): S[f(i)].append(i)
for comp_ in sorted(S.values(), key=len, reverse=True):
    cs = set(comp_)
    najw = max(comp_, key=lambda i: len(Z[i][0]))
    # zachłanne pokrycie składowej kostkami
    zostalo = set(cs); zar = []
    while zostalo:
        b = max(comp_, key=lambda i: len(Z[i][0] & zostalo)); zar.append(b); zostalo -= Z[b][0]
    L = collections.Counter(len(soft[i]) for i in comp_)
    pel = sum(1 for i in comp_ if Z[i][1] == 1 << len(soft[i]))
    print(f"składowa {len(comp_):4d}: L1 {dict(sorted(L.items()))} | pełnych kostek {pel} | największa kostka pokrywa "
          f"{len(Z[najw][0])} klas (L1 = {len(soft[najw])}, dobrych podzbiorów {Z[najw][1]}) | zarodków do pokrycia: {len(zar)} "
          f"(L1 zarodków {[len(soft[i]) for i in zar]})")
