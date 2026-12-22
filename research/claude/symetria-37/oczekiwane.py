# Autor: Claude, 22.12.2026. Które grafy katalogu (3,7,22) mają symetrię rzędu p o k cyklach (typ (p,k))?
# To jest "klucz odpowiedzi" do ślepego testu szukaj.py.
import sys, json, collections
sys.path.insert(0, 'analysis')
from pierwsze_grafy import g6
from pynauty import Graph, autgrp
N = 22
G = [g6(l.strip()) for l in open('data/r37_22.g6') if l.strip()]
def grupa(gens):
    e = tuple(range(N)); el = {e}; fr = [e]
    while fr:
        nf = []
        for g in fr:
            for h in gens:
                x = tuple(h[g[i]] for i in range(N))
                if x not in el: el.add(x); nf.append(x)
        fr = nf
    return el
def typ(g):
    seen = set(); dl = []
    for i in range(N):
        if i in seen: continue
        L = 0; j = i
        while j not in seen: seen.add(j); j = g[j]; L += 1
        dl.append(L)
    c = collections.Counter(dl); c.pop(1, None)
    if len(c) == 1:
        (p, k), = c.items()
        if all(p % d for d in range(2, p)): return (p, k)      # tylko elementy rzędu pierwszego
    return None
wynik = collections.defaultdict(set)
for i, A in enumerate(G):
    gens = autgrp(Graph(N, adjacency_dict={v: [u for u in range(N) if A[v][u]] for v in range(N)}))[0]
    for g in grupa([tuple(x) for x in gens]):
        t = typ(g)
        if t: wynik[t].add(i)
print(json.dumps({f"{p},{k}": sorted(s) for (p, k), s in sorted(wynik.items())}))
