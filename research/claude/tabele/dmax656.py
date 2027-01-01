#!/usr/bin/env python3
"""Claude, 1.01.2027: rozkład D(u, v) (liczba wierzchołków rozdzielających u i v) na znanych (5,5,42), osobno dla par
połączonych krawędzią czerwoną i niebieską; zgodność = 40 − D (wierzchołki widzące u i v w tym samym kolorze).
W K43 para z para_D22 ma zgodność 41 − D ≤ 19. D nie zmienia się przy zamianie kolorów, więc 328 grafów wystarcza."""
import sys
from collections import Counter
def g6(line):
    line = line.strip(); n = ord(line[0]) - 63; bits = []
    for ch in line[1:]:
        v = ord(ch) - 63; bits.extend((v >> (5 - k)) & 1 for k in range(6))
    adj = [0] * n; t = 0
    for j in range(1, n):
        for i in range(j):
            if bits[t]: adj[i] |= 1 << j; adj[j] |= 1 << i
            t += 1
    return n, adj
h = {0: Counter(), 1: Counter()}; hc = {0: Counter(), 1: Counter()}
for line in open(sys.argv[1]):
    if not line.strip(): continue
    n, adj = g6(line)
    for u in range(n):
        for v in range(u + 1, n):
            m = ((1 << n) - 1) & ~(1 << u) & ~(1 << v)
            D = bin((adj[u] ^ adj[v]) & m).count('1')
            kol = adj[u] >> v & 1
            h[kol][D] += 1
            cr = bin(adj[u] & adj[v] & m).count('1')
            hc[kol][(cr, 40 - D - cr)] += 1
for kol in (1, 0):
    nazwa = 'czerwone' if kol else 'niebieskie'
    print(f"pary {nazwa}: D od {min(h[kol])} do {max(h[kol])}; rozkład: " + ', '.join(f"{d}:{c}" for d, c in sorted(h[kol].items())))
    top = [k for k in hc[kol] if 40 - sum(k) >= max(h[kol]) - 1]
    print(f"  najbardziej rozdzielone (D ≥ {max(h[kol]) - 1}): (|wsp. czerw.|, |wsp. nieb.|): " +
          ', '.join(f"{k}:{hc[kol][k]}" for k in sorted(top)))
