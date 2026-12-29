# Claude, 29.12.2026: weryfikacja propozycji (Astra/GPT) o wspólnych sąsiedztwach. Generujemy WSZYSTKIE (3,5)-grafy
# (bez trójkąta, α ≤ 4) do 13 wierzchołków przez dokładanie wierzchołka + kanonizację (pynauty), i dla n = 10..13 liczymy:
# (a) liczbę klas, (b) ile zawiera wzorzec I = indukowany C5 + wierzchołek z dokładnie jednym sąsiadem na nim,
# (c) najmniejszą liczbę indukowanych C5, (d) opis wyjątków. Teza: 313/105/12/1 klas, 429/431 z wzorcem, p ≥ 2(n−9).
import itertools, pynauty
def cert(n, E):
    adj = {v: [] for v in range(n)}
    for u, v in E: adj[u].append(v); adj[v].append(u)
    return pynauty.certificate(pynauty.Graph(n, adjacency_dict=adj))
def alpha_ok(n, N):           # brak zbioru niezależnego rozmiaru 5
    for S in itertools.combinations(range(n), 5):
        if all(b not in N[a] for a, b in itertools.combinations(S, 2)): return False
    return True
poz = {1: [(1, frozenset())]}
for n in range(1, 13):
    nowe = {}
    for _, E in poz[n]:
        N = [set() for _ in range(n + 1)]
        for u, v in E: N[u].add(v); N[v].add(u)
        for k in range(0, n + 1):
            for S in itertools.combinations(range(n), k):
                if any(b in N[a] for a, b in itertools.combinations(S, 2)): continue   # trójkąt przez nowy wierzchołek
                E2 = E | {(s, n) for s in S}
                M = [set(x) for x in N]; 
                for s in S: M[s].add(n); M[n].add(s)
                # α ≤ 4: wystarczy sprawdzić zbiory zawierające n
                nie = [v for v in range(n) if v not in M[n]]
                if any(all(b not in M[a] for a, b in itertools.combinations(T, 2)) for T in itertools.combinations(nie, 4)): continue
                c = cert(n + 1, E2)
                if c not in nowe: nowe[c] = E2
    poz[n + 1] = [(c, E) for c, E in nowe.items()]
    print(n + 1, len(poz[n + 1]), flush=True)
def analiza(n, E):
    N = [set() for _ in range(n)]
    for u, v in E: N[u].add(v); N[v].add(u)
    C5 = []
    for S in itertools.combinations(range(n), 5):
        if all(len(N[a] & set(S)) == 2 for a in S):
            if all(len(N[a] & set(S)) == 2 for a in S): C5.append(S)
    wz = any(len(N[w] & set(S)) == 1 for S in C5 for w in range(n) if w not in S)
    st = sorted(len(N[v]) for v in range(n))
    return wz, len(C5), st
for n in range(10, 14):
    z = 0; pmin = 10**9; wyj = []
    for _, E in poz[n]:
        wz, p, st = analiza(n, E); z += wz; pmin = min(pmin, p)
        if not wz: wyj.append((p, st[0], st[-1], len(E)))
    print(f"n={n}: klas {len(poz[n])}, z wzorcem I {z}, min liczba indukowanych C5 {pmin} (teza p>=2(n-9)={2*(n-9)}), "
          f"wyjatki (C5, min st, max st, krawedzie): {wyj}")
