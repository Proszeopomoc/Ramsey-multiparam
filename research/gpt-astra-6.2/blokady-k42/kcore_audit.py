import sys
from pathlib import Path
from collections import Counter

def adjacency(row):
    row = row.removeprefix(b'>>graph6<<')
    assert row[0] - 63 == 42 and len(row) == 145
    bits = iter((x - 63) >> k & 1 for x in row[1:] for k in range(5, -1, -1))
    adj = [0] * 42
    for j in range(42):
        for i in range(j):
            if next(bits):
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj

def core_size(adj, k):
    mask = (1 << len(adj)) - 1
    while True:
        keep = sum(1 << i for i, neighbors in enumerate(adj)
                   if mask >> i & 1 and (neighbors & mask).bit_count() >= k)
        if keep == mask:
            return mask.bit_count()
        mask = keep

sizes = {k: Counter() for k in range(19, 24)}
extrema = Counter()
for row in Path(sys.argv[1]).read_bytes().splitlines():
    adj = adjacency(row)
    for graph in [adj, [((1 << 42) - 1) ^ (1 << i) ^ a for i, a in enumerate(adj)]]:
        degrees = [a.bit_count() for a in graph]
        extrema[min(degrees), max(degrees)] += 1
        for k, counts in sizes.items():
            counts[core_size(graph, k)] += 1
print("degree extrema:", extrema)
for k, counts in sizes.items():
    print(k, sorted(counts.items()))
