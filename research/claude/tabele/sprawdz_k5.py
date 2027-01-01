#!/usr/bin/env python3
"""Niezależny sprawdzacz: czy graf g6 (stdin, jeden na wiersz) ma jednobarwną K5. Wypisuje liczbę złych."""
import sys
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
def ma(adj, cand, k):
    if k == 0: return True
    while cand:
        i = (cand & -cand).bit_length() - 1; cand &= cand - 1
        if ma(adj, cand & adj[i], k - 1): return True
    return False
zle = ok = 0
for line in sys.stdin:
    if not line.strip(): continue
    n, adj = g6(line); full = (1 << n) - 1
    comp = [(~adj[i]) & full & ~(1 << i) for i in range(n)]
    if ma(adj, full, 5) or ma(comp, full, 5): zle += 1
    else: ok += 1
print(f"dobrych: {ok}, z jednobarwną K5: {zle}")
