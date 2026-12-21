"""Exact coverage of the line-42 blocking pattern. Canonicalization reused from commit 663c17b."""

import itertools
import json
import sys
from pathlib import Path


def decode(s):
    n = ord(s[0]) - 63
    assert n == 42
    rows = [0] * n
    for bit, (j, i) in enumerate((j, i) for j in range(n) for i in range(j)):
        if (ord(s[1+bit//6])-63) & (32 >> (bit % 6)):
            rows[i] |= 1 << j
            rows[j] |= 1 << i
    return rows


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def canonical(rows, allowed):
    """Equitable refinement, then exhaustive individualization of tied cells."""
    def visit(cells):
        while True:
            out = []
            for cell in cells:
                if cell.bit_count() == 1:
                    out.append(cell)
                    continue
                groups = {}
                for i in vertices(cell):
                    key = tuple((rows[i] & block).bit_count() for block in cells)
                    groups[key] = groups.get(key, 0) | (1 << i)
                out.extend(groups[k] for k in sorted(groups))
            if len(out) == len(cells):
                break
            cells = out
        for j, cell in enumerate(cells):
            if cell.bit_count() > 1:
                return min(visit(cells[:j]+[1 << i, cell ^ (1 << i)]+cells[j+1:])
                           for i in vertices(cell))
        p = [x.bit_length()-1 for x in cells]
        key = tuple(sum(((rows[i] >> j) & 1) << k for k,j in enumerate(p)) for i in p)
        return key, p
    return visit([allowed])


ALL = (1 << 42)-1


def form(rows, mask):
    e2 = sum((rows[i] & mask).bit_count() for i in vertices(mask))
    total = mask.bit_count()*(mask.bit_count()-1)
    choices = []
    for swap in (False, True):
        if (swap and e2*2 < total) or (not swap and e2*2 > total):
            continue
        coloured = [r ^ (ALL ^ (1 << i)) for i,r in enumerate(rows)] if swap else rows
        key, order = canonical(coloured, mask)
        choices.append((key, order, swap))
    return min(choices)


def run(catalog, result):
    graphs = [decode(s) for s in Path(catalog).read_text().splitlines()]
    assert len(graphs)==328
    base = graphs[41]
    free = sorted(map(int,Path(result).read_text().splitlines()[1].split()))
    assert len(set(free))==len(free)==262
    pairs = [(i,j) for j in range(42) for i in range(j)]
    colour = {(i,j):(base[i]>>j)&1 for i,j in pairs}
    var = {pairs[e]:k for k,e in enumerate(free)}
    clauses=set()
    for five in itertools.combinations(range(42),5):
        fixed=set()
        mask=0
        for edge in itertools.combinations(five,2):
            if edge in var:
                mask |= 1<<var[edge]
            else:
                fixed.add(colour[edge])
                if len(fixed)==2: break
        for c in (0,1):
            if 1-c in fixed: continue
            clauses.add((mask,c))
    full=(1<<len(free))-1
    index={form(g,ALL)[0]:i+1 for i,g in enumerate(graphs)}
    assert len(index)==328
    counts={}
    def explore(red,blue):
        while True:
            force=[0,0]
            for mask,c in clauses:
                if mask & (red if c==0 else blue): continue
                left=mask & ~(red|blue)
                if not left:return
                if left & (left-1)==0:force[1-c]|=left
            if force[0]&force[1]:return
            if not any(force):break
            red|=force[1];blue|=force[0]
        rest=full & ~(red|blue)
        if rest:
            bit=rest & -rest
            explore(red|bit,blue)
            explore(red,blue|bit)
            return
        g=base.copy()
        for edge,k in var.items():
            a,b=edge
            if colour[edge] != ((red>>k)&1):
                g[a]^=1<<b;g[b]^=1<<a
        assert all(any(((g[a]>>b)&1)!=((g[five[0]]>>five[1])&1) for a,b in itertools.combinations(five,2)) for five in itertools.combinations(range(42),5))
        line=index.get(form(g,ALL)[0],0)
        counts[line]=counts.get(line,0)+1
    explore(0,0)
    return dict(valid_labelled=sum(counts.values()),known_classes=len(set(counts)-{0}),
                outside_catalog=counts.get(0,0),line_counts=sorted(counts.items()))
if __name__=='__main__':
    print(json.dumps(run(*sys.argv[1:]),indent=2))
