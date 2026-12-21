"""Reconstruct every surviving K4 clause and check nonextendibility."""
import itertools
import sys
from pathlib import Path


def has_extension(red, blue, r=0, b=0):
    while True:
        units = [0, 0]
        shortest = 5
        pivot = 0
        for clauses, opposite, side in ((red, b, 0), (blue, r, 1)):
            for mask in clauses:
                if mask & opposite:
                    continue
                remaining = mask & ~(r | b)
                size = remaining.bit_count()
                if not size:
                    return False
                if size == 1:
                    units[side] |= remaining
                if size < shortest:
                    shortest = size
                    pivot = remaining & -remaining
        if units[0] & units[1]:
            return False
        if not any(units):
            break
        b |= units[0]
        r |= units[1]
    return not pivot or has_extension(red, blue, r | pivot, b) or has_extension(red, blue, r, b | pivot)


def verify(graph, row):
    line, count, nclauses, *edges = map(int, row.split())
    free = set(edges)
    assert count == len(edges) == len(free) and all(0 <= e < 861 for e in free)
    adj = [[0]*42 for _ in range(2)]
    for j in range(42):
        for i in range(j):
            e = j*(j-1)//2+i
            if e not in free:
                colour = (ord(graph[1+e//6])-63) >> (5-e%6) & 1
                adj[colour][i] |= 1 << j
    clauses = [[], []]
    for colour, rows in enumerate(adj):
        def collect(pool, chosen, size):
            if size == 4:
                clauses[colour].append(chosen)
                return
            while pool:
                v = pool & -pool
                pool ^= v
                collect(pool & rows[v.bit_length()-1], chosen|v, size+1)
        collect((1<<42)-1, 0, 0)
    assert sum(map(len, clauses)) == nclauses
    assert not has_extension(clauses[1], clauses[0]), line


if __name__ == '__main__':
    graphs = Path(sys.argv[1]).read_text().splitlines()
    rows = Path(sys.argv[2]).read_text().splitlines()
    ids = [int(row.split()[0]) for row in rows]
    assert len(graphs)==328 and ids==[i for i in range(1,329) if i not in (42,255)]
    for line,row in zip(ids,rows):
        verify(graphs[line-1],row)
    print('Verified all 326 partial patterns')
