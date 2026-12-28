# Skupiska (Claude, 28.12.2026): graf „różnią się jedną krawędzią” na katalogu, jego składowe spójne.
# Użycie: skupiska.py katalog_kan.g6 idx.txt flips_kan.g6 [katalog_dop_kan.g6 flips_dop_kan.g6]
# Pliki *_kan to wyjście labelg (ta sama kolejność co wejście). Dla katalogów „z dokładnością do dopełnienia”
# podaje się też kanoniczne dopełnienia i klasa grafu to para {G, dopełnienie G}.
import sys, collections
def rd(p): return [x.strip() for x in open(p) if x.strip()]
kat = rd(sys.argv[1]); idx = [int(x) for x in rd(sys.argv[2])]; fl = rd(sys.argv[3])
diag = len(sys.argv) > 4
key = {}
for i, c in enumerate(kat): key[c] = i
if diag:
    katd = rd(sys.argv[4]); fld = rd(sys.argv[5])
    for i, c in enumerate(katd): key.setdefault(c, i)
N = len(kat); par = list(range(N))
def f(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
poza = 0; deg = [0]*N
for k, (i, c) in enumerate(zip(idx, fl)):
    j = key.get(c)
    if j is None and diag: j = key.get(fld[k])
    if j is None: poza += 1; continue
    deg[i] += 1
    a, b = f(i), f(j)
    if a != b: par[a] = b
roz = collections.Counter(f(i) for i in range(N))
sz = sorted(roz.values(), reverse=True)
izol = sum(1 for i in range(N) if deg[i] == 0)
print(f"grafów {N}, zmian jednej krawędzi {len(fl)}, poza katalogiem {poza}; skupisk {len(sz)}, "
      f"izolowanych {izol} ({100*izol/N:.1f}%), największe skupisko {sz[0]} ({100*sz[0]/N:.1f}%), "
      f"rozmiary {sz[:8]}{' …' if len(sz) > 8 else ''}")
