"""Audit the first 37 labelled vertices of each graph6 entry.

A loop means that the pairwise test admits two identical profiles. A loop
or failure of the five-class test leaves the core undecided.
"""
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json
import sys
from anchor_shapes import adjacency


def audit(row):
    red, blue = adjacency(row)
    full = (1 << 37) - 1
    graphs = [[a & full for a in g[:37]] for g in (blue, red)]
    clauses = []
    for c, g in enumerate(graphs):
        for i in range(37):
            for j in range(i):
                if not (g[i] >> j & 1):
                    continue
                common = g[i] & g[j] & ((1 << j)-1)
                while common:
                    v = common & -common
                    common ^= v
                    for k in range(v.bit_length(), j):
                        if (common & g[v.bit_length()-1]) >> k & 1:
                            clauses.append(((1<<i)|(1<<j)|v|(1<<k),c))
    profiles = []

    def search(r, b):
        while True:
            implied = [0,0]
            cut = 0
            shortest = 5
            for mask, c in clauses:
                if mask & (b if c else r):
                    continue
                free = mask & ~(r|b)
                if not free:
                    return
                n = free.bit_count()
                if n == 1:
                    implied[1-c] |= free
                if n < shortest:
                    shortest, cut = n, free & -free
            if implied[0] & implied[1]:
                return
            if not any(implied):
                break
            b |= implied[0]
            r |= implied[1]
        free = full & ~(r|b)
        if not free:
            profiles.append(r)
            return
        split = cut or free & -free
        search(r|split,b)
        search(r,b|split)

    search(0,0)
    @lru_cache(None)
    def triangle(mask,c):
        g=graphs[c]
        while mask:
            v=mask & -mask
            mask ^= v
            neighbors=mask & g[v.bit_length()-1]
            while neighbors:
                w=neighbors & -neighbors
                neighbors ^= w
                if neighbors & g[w.bit_length()-1]:
                    return True
        return False

    def compatible(p,q):
        return not triangle(p&q,1) or not triangle(full & ~(p|q),0)

    joins=[set() for _ in profiles]
    for i,p in enumerate(profiles):
        if compatible(p,p):
            return dict(profiles=len(profiles),result="loop")
        for j in range(i):
            if compatible(p,profiles[j]):
                joins[i].add(j)
                joins[j].add(i)
    colors={}
    def paint():
        if len(colors)==len(profiles):
            return True
        def used(i):
            return {colors[j] for j in joins[i] if j in colors}
        i=max((i for i in range(len(profiles)) if i not in colors),
              key=lambda i:(len(used(i)),len(joins[i])))
        forbidden=used(i)
        for k in range(min(5,1+len(set(colors.values())))):
            if k not in forbidden:
                colors[i]=k
                if paint():
                    return True
                del colors[i]
        return False
    ok=paint()
    return dict(profiles=len(profiles),result="blocked" if ok else "undecided",
                classes=[colors[i] for i in range(len(profiles))] if ok else [],
                masks=profiles)


if __name__=="__main__":
    rows=Path(sys.argv[1]).read_bytes().splitlines()
    for i,row in enumerate(rows[:int(sys.argv[2])] if len(sys.argv)>2 else rows,1):
        print(json.dumps(dict(row=i,**audit(row))),flush=True)
