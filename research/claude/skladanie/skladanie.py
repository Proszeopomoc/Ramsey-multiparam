# Autor: Claude, 24.12.2026. „Składanie na pół”: inwolucje (automorfizmy rzędu 2) grafów maksymalnych w rodzinach (k,k).
# Dla każdego grafu: |Aut|, liczba inwolucji, liczby punktów stałych; dla inwolucji bez punktów stałych dodatkowo
# szkielet (graf ilorazowy B+C) i czy jest on sam grafem (k,k). Uruchamiać z katalogu głównego repo.
import sys, collections, itertools; sys.path.insert(0, 'analysis')
from pierwsze_grafy import g6
from pynauty import Graph, autgrp, certificate
def gr(A, n): return Graph(n, adjacency_dict={v: [u for u in range(n) if A[v][u]] for v in range(n)})
def grupa(gens, n):
    e = tuple(range(n)); el = {e}; fr = [e]
    while fr:
        nf = []
        for g in fr:
            for h in gens:
                x = tuple(h[g[i]] for i in range(n))
                if x not in el: el.add(x); nf.append(x)
        fr = nf
    return el
def mono(A, n, k):
    for Q in itertools.combinations(range(n), k):
        e = [A[a][b] for a, b in itertools.combinations(Q, 2)]
        if all(e) or not any(e): return True
    return False
rodziny = [("(3,3) n=5: C5", [[1 if (i - j) % 5 in (1, 4) else 0 for j in range(5)] for i in range(5)], 3)]
for plik, k in (("data/r44_16.g6", 4), ("data/r44_17.g6", 4), ("data/r55_42some.g6", 5)):
    for l in open(plik):
        if l.strip(): rodziny.append((plik, g6(l.strip()), k))
stat = collections.defaultdict(collections.Counter); przyklady = {}
for nazwa, A, k in rodziny:
    n = len(A); gens, size = autgrp(gr(A, n))[:2]; size = round(size)
    G = grupa([tuple(g) for g in gens], n) if size <= 100000 else set()
    inw = [g for g in G if g != tuple(range(n)) and all(g[g[i]] == i for i in range(n))]
    fix = sorted({sum(g[i] == i for i in range(n)) for g in inw})
    klucz = nazwa if nazwa.startswith("(") else f"{nazwa} n={n}"
    stat[klucz]["grafów"] += 1
    stat[klucz][f"|Aut|={size}"] += 1
    stat[klucz]["z inwolucją" if inw else "bez inwolucji"] += 1
    for f in fix: stat[klucz][f"inwolucja z {f} punktami stałymi"] += 1
    if inw and 0 in fix and klucz not in przyklady:
        g = next(g for g in inw if all(g[i] != i for i in range(n)))
        reps = []; seen = set()
        for i in range(n):
            if i not in seen: reps.append(i); seen |= {i, g[i]}
        m = len(reps); Bc = [[A[reps[a]][reps[b]] for b in range(m)] for a in range(m)]
        przyklady[klucz] = (m, mono(Bc, m, k))
for k, c in stat.items():
    print(k); [print(f"   {x}: {v}") for x, v in sorted(c.items())]
for k, (m, mo) in przyklady.items():
    print(f"{k}: szkielet po złożeniu ma {m} wierzchołków; zawiera jednobarwną K_k: {mo}")

# Jak bardzo połówki są „bliźniacze”: dla inwolucji g bez punktów stałych, pary {i, g(i)}.
# Dla dwóch par a, b: krawędź i–j (B) i krawędź i–g(j) (C). B == C znaczy, że para b „widzi” obu bliźniaków z a tak samo.
print("\nBliźniaczość połówek (inwolucje bez punktów stałych):")
for nazwa, A, k in rodziny:
    n = len(A); gens, size = autgrp(gr(A, n))[:2]
    if round(size) == 1: continue
    G = grupa([tuple(g) for g in gens], n)
    for g in G:
        if g != tuple(range(n)) and all(g[g[i]] == i and g[i] != i for i in range(n)):
            reps = []; seen = set()
            for i in range(n):
                if i not in seen: reps.append(i); seen |= {i, g[i]}
            m = len(reps); rowne = sum(A[reps[a]][reps[b]] == A[reps[a]][g[reps[b]]] for a in range(m) for b in range(a + 1, m))
            wew = sum(A[r][g[r]] for r in reps)
            stat2 = (n, m, rowne, m * (m - 1) // 2, wew)
            przyklady.setdefault(("bl", n), collections.Counter())[stat2] += 1
            break
for key, c in przyklady.items():
    if isinstance(key, tuple):
        for (n, m, r, tot, wew), cnt in sorted(c.items()):
            print(f"  n={n}: {cnt} graf(ów): pary par z B = C: {r}/{tot} ({100*r/tot:.0f}%), czerwonych krawędzi wewnątrz par: {wew}/{m}")
