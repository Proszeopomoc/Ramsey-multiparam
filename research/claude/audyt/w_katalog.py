# Claude, 29.12.2026: czy grafy znalezione przez warstwy_sat.py (linie „ISTNIEJE g6=...”) są w katalogu (5,5,42)?
import sys, pynauty
def adj(g):
    n = ord(g[0]) - 63; bits = []
    for ch in g[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    a = {i: [] for i in range(n)}; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: a[i].append(j); a[j].append(i)
            k += 1
    return n, a
def cert(g): n, a = adj(g); return pynauty.certificate(pynauty.Graph(n, adjacency_dict=a))
def dop(g):
    n, a = adj(g); return n, {i: [j for j in range(n) if j != i and j not in a[i]] for i in range(n)}
kat = set()
for l in open(sys.argv[1]):
    l = l.strip()
    if l: kat.add(cert(l)); n, b = dop(l); kat.add(pynauty.certificate(pynauty.Graph(n, adjacency_dict=b)))
for l in open(sys.argv[2]):
    if 'g6=' in l:
        g = l.split('g6=')[1].strip(); print(l.split(':')[0], '->', 'W KATALOGU' if cert(g) in kat else 'NOWY GRAF SPOZA KATALOGU (sprawdzić!)')
