# Autor: Claude, 24.12.2026. Kontrola łamania symetrii w sym55.py: zbiór klas izomorfizmu rozwiązań z --sb i bez musi być ten sam.
import sys, subprocess, itertools
from pysat.solvers import Cadical153
from pynauty import Graph, certificate
def klasy(s, t, n, p, k, sb):
    args = ['python3', 'sym55.py', str(s), str(t), str(n), str(p), str(k), '/tmp/kk.cnf'] + (['--sb'] if sb else [])
    subprocess.run(args, capture_output=True)
    L = open('/tmp/kk.cnf').read().split('\n'); nv = int(L[0].split()[2])
    cl = [list(map(int, l.split()[:-1])) for l in L[1:] if l.strip()]
    # odtworzenie orbit jak w sym55.py
    sig = list(range(n))
    for c in range(k):
        for j in range(p): sig[c*p + j] = c*p + (j+1) % p
    orb = {}; v = 0
    for i in range(n):
        for j in range(i+1, n):
            if (i, j) in orb: continue
            v += 1; a, b = i, j
            while True:
                orb[(min(a, b), max(a, b))] = v; a, b = sig[a], sig[b]
                if (min(a, b), max(a, b)) == (i, j): break
    S = Cadical153(bootstrap_with=cl); out = set()
    while S.solve():
        m = S.get_model()[:nv]; pos = {x for x in m if x > 0}
        adj = {x: [] for x in range(n)}
        for (a, b), o in orb.items():
            if o in pos: adj[a].append(b); adj[b].append(a)
        g = Graph(n, adjacency_dict=adj); out.add(certificate(g))
        S.add_clause([-x for x in m])
    return out
for c in [tuple(map(int, sys.argv[1:6]))]:
    a, b = klasy(*c, False), klasy(*c, True)
    print(c, "klas bez sb:", len(a), "z sb:", len(b), "zgodne:", a == b)
