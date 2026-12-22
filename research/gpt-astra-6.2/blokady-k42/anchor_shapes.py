"""Count rooted oriented 4-by-4 shapes and find catalogue witnesses."""
from itertools import permutations
from collections import Counter
import json
import sys
from pathlib import Path


def shape_table():
    table = {}
    counts = Counter()
    orders = list(permutations(range(4)))
    for mask in range(1 << 16):
        rows = [(mask >> (4*i)) & 15 for i in range(4)]
        if 15 in rows or rows[0] | rows[1] | rows[2] | rows[3] != 15:
            continue
        if mask not in table:
            orbit = set()
            for order in orders:
                permuted = [sum(((r >> j) & 1) << i for i, j in enumerate(order)) for r in rows]
                for a,b,c,d in permutations(permuted):
                    orbit.add(a | b << 4 | c << 8 | d << 12)
            assert min(orbit) == mask
            table.update(dict.fromkeys(orbit, mask))
        counts[table[mask]] += 1
    return table, counts


def adjacency(line):
    n = line[0] - 63
    assert n == 42 and len(line) == 145
    bits = iter((x - 63) >> k & 1 for x in line[1:] for k in range(5,-1,-1))
    red = [0]*n
    for j in range(n):
        for i in range(j):
            if next(bits):
                red[i] |= 1 << j
                red[j] |= 1 << i
    blue = [((1 << n)-1) ^ (1 << i) ^ a for i,a in enumerate(red)]
    return red,blue


def cliques(adj, mask, prefix=(), size=4):
    if len(prefix) == size:
        yield prefix
        return
    while mask.bit_count() >= size-len(prefix):
        bit = mask & -mask
        mask ^= bit
        v = bit.bit_length()-1
        yield from cliques(adj, mask & adj[v], prefix+(v,), size)


def observe(data, table, total):
    seen = {}
    for number, line in enumerate(data.splitlines(),1):
        red,blue = adjacency(line)
        for flipped,(r,b) in enumerate([(red,blue),(blue,red)]):
            for v in range(42):
                cols = list(cliques(r,b[v]))
                for left in cliques(b,r[v]):
                    for right in cols:
                        raw = sum(((r[a] >> z) & 1) << (4*i+j)
                                  for i,a in enumerate(left) for j,z in enumerate(right))
                        kind = table[raw]
                        if kind not in seen:
                            seen[kind] = dict(line=number,flipped=flipped,root=v,A=left,B=right,mask=raw)
                            if len(seen) == total:
                                return seen
    return seen


if __name__ == "__main__":
    table, counts = shape_table()
    seen = observe(Path(sys.argv[1]).read_bytes(), table, len(counts))
    data = Path(sys.argv[1]).read_bytes().splitlines()
    for line in {w["line"] for w in seen.values()}:
        red, blue = adjacency(data[line-1])
        for graph in (red, blue):
            assert next(cliques(graph, (1 << 42)-1, size=5), None) is None
    assert len(table) == 2*15**4 - 2**16
    out = dict(labelled=len(table),classes=len(counts),observed=len(seen),
               missing=sorted(counts.keys()-seen.keys()),witnesses=seen)
    print(json.dumps(out, indent=1))
