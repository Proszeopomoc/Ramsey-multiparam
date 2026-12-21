"""Reconstruct the K41-card components and verify cross-component edge edits."""
import hashlib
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


def components(graphs):
    owner = {}
    neighbours = [set() for _ in graphs]
    for k, graph in enumerate(graphs):
        for v in range(42):
            key = form(graph, ALL ^ (1 << v))[0]
            bucket = owner.setdefault(key, set())
            for j in bucket - {k}:
                neighbours[k].add(j)
                neighbours[j].add(k)
            bucket.add(k)
    unseen = set(range(len(graphs)))
    groups = []
    while unseen:
        start = min(unseen)
        stack = [start]
        unseen.remove(start)
        group = []
        while stack:
            i = stack.pop()
            group.append(i)
            new = neighbours[i] & unseen
            stack.extend(new)
            unseen -= new
        groups.append(sorted(group))
    return sorted(groups,key=len), sum(map(len,neighbours))//2


def check(graphs, witness):
    i,j = (witness[k]-1 for k in ('source_line','target_line'))
    p = witness['permutation']
    assert sorted(p) == list(range(42))
    diffs = [[a,b] for a,b in itertools.combinations(range(42),2)
             if ((graphs[i][a]>>b) ^ (graphs[j][p[a]]>>p[b]) ^ witness['swap']) & 1]
    assert diffs == witness['flips']
    return len(diffs)


def main():
    digest = hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()
    if digest != '067902e853d87b49bcef0d1d4c0e3bbadd238ee18bc65341b079a3ca4780eccb':
        raise ValueError('unexpected catalogue SHA-256')
    graphs = [decode(s) for s in Path(sys.argv[1]).read_text().splitlines() if s]
    groups, edges = components(graphs)
    print('K41 components:',list(map(len,groups)),'edges:',edges,flush=True)
    assert list(map(len,groups)) == [48,280] and edges == 1269
    small = groups[0]
    if sys.argv[2] == 'prepare':
        lines = Path(sys.argv[1]).read_text().splitlines()
        Path(sys.argv[3]).write_text(''.join(lines[i]+'\n' for i in small))
        print('small component (1-based):',[i+1 for i in small])
    elif sys.argv[2] == 'verify':
        ws = json.loads(Path(sys.argv[3]).read_text())
        assert len(ws) == 32
        assert len({(w['source_line'],w['target_line']) for w in ws}) == len(ws)
        for w in ws:
            assert w['source_line']-1 in small and w['target_line']-1 in groups[1]
            assert check(graphs,w) == 4 and len(set(sum(w['flips'], []))) == 8
        print('verified cross-component pairs:',len(ws))
    elif sys.argv[2] == 'search':
        targets = {}
        for j in range(len(graphs)):
            key,order,swap = form(graphs[j],ALL)
            targets[key] = j,order,swap
        witnesses = {}
        endpoints = [0]*5
        for line in Path(sys.argv[3]).read_text().splitlines():
            start,*edits = line.split()
            i = small[int(start)]
            graph = graphs[i].copy()
            flips = []
            for a,b in (map(int,e.split('-')) for e in edits):
                graph[a] ^= 1 << b
                graph[b] ^= 1 << a
                flips.append(sorted((a,b)))
            key,order,swap = form(graph,ALL)
            endpoints[len(flips)] += 1
            if key not in targets:
                raise ValueError('endpoint outside catalogue')
            j,other,sw = targets[key]
            if j not in small:
                perm = [0]*42
                for a,b in zip(order,other): perm[a] = b
                w = dict(source_line=i+1,target_line=j+1,permutation=perm,
                         swap=swap^sw,flips=sorted(flips))
                check(graphs,w)
                assert len(flips) == 4
                witnesses.setdefault((i,j),w)
        Path(sys.argv[4]).write_text('[\n'+',\n'.join(json.dumps(witnesses[k]) for k in sorted(witnesses))+'\n]'+'\n')
        print('first-valid endpoints by depth:',endpoints[1:])
        print('distinct cross-component pairs:',len(witnesses))
    else:
        raise ValueError('expected prepare, verify or search')

if __name__ == '__main__':
    main()
