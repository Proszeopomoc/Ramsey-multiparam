# Autor: Claude, 22.12.2026. Ślepy test: czy szukanie grafów z narzuconą symetrią odnajduje "ukryte" wyspy (3,7)?
# Szukanie NIE korzysta z katalogu. Katalog służy tylko do porównania wyników na końcu.
# Użycie: python3 szukaj.py p k [limit_s]   symetria rzędu p (pierwsza): k cykli długości p, reszta punktów stałych.
import sys, time, itertools, json
from pysat.solvers import Cadical153
from pynauty import Graph, certificate

S, T, N = 3, 7, 22
p, k = int(sys.argv[1]), int(sys.argv[2]); TL = float(sys.argv[3]) if len(sys.argv) > 3 else 600
assert p * k <= N
sig = list(range(N))
for c in range(k):
    for j in range(p): sig[c*p + j] = c*p + (j+1) % p

orb = {}                                   # krawędź -> numer zmiennej (orbita krawędzi pod sigma)
for i in range(N):
    for j in range(i+1, N):
        if (i, j) in orb: continue
        v = len(set(orb.values())) + 1; a, b = i, j
        while True:
            e = (min(a, b), max(a, b)); orb[e] = v
            a, b = sig[a], sig[b]
            if (min(a, b), max(a, b)) == (i, j): break
E = lambda a, b: orb[(min(a, b), max(a, b))]
nv = max(orb.values())

t0 = time.time(); sol = Cadical153(); seen = set()
for Q in itertools.combinations(range(N), S):            # brak K3 (krawędzie)
    c = frozenset(-E(a, b) for a, b in itertools.combinations(Q, 2))
    if c not in seen: seen.add(c); sol.add_clause(sorted(c))
for Q in itertools.combinations(range(N), T):            # brak niezależnego K7
    c = frozenset(E(a, b) for a, b in itertools.combinations(Q, 2))
    if c not in seen: seen.add(c); sol.add_clause(sorted(c))
tbuild = time.time() - t0

def cert(x):
    adj = {v: [] for v in range(N)}
    for (a, b), o in orb.items():
        if x[o-1] > 0: adj[a].append(b); adj[b].append(a)
    return certificate(Graph(N, adjacency_dict=adj))

klasy = {}; nsol = 0; pelne = True
while sol.solve():
    m = sol.get_model()[:nv]; nsol += 1
    c = cert(m); klasy.setdefault(c, m)
    sol.add_clause([-l for l in m])                      # blokuj to etykietowanie
    if time.time() - t0 > TL: pelne = False; break

# porównanie z katalogiem (dopiero tutaj)
sys.path.insert(0, 'analysis')
from pierwsze_grafy import g6
G = [g6(l.strip()) for l in open('data/r37_22.g6') if l.strip()]
idx = {certificate(Graph(N, adjacency_dict={v: [u for u in range(N) if A[v][u]] for v in range(N)})): i for i, A in enumerate(G)}
znalezione = sorted(idx.get(c, -1) for c in klasy)
print(json.dumps({"p": p, "k": k, "stale": N - p*k, "zmiennych": nv, "klauzul": len(seen),
                  "budowa_s": round(tbuild, 1), "czas_s": round(time.time() - t0, 1),
                  "etykietowan": nsol, "klas": len(klasy), "pelne": pelne,
                  "spoza_katalogu": znalezione.count(-1), "katalog": [i for i in znalezione if i >= 0]}))
