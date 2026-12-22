"""Audit one reproducible triple of disjoint induced C5s per catalogue row."""
from itertools import combinations
from pathlib import Path
import json
import sys
from anchor_shapes import adjacency

WIDTH=1<<15
ALL=(1<<WIDTH)-1


def bit_column(i):
    run=1<<i
    return (ALL//((1<<(2*run))-1))*(((1<<run)-1)<<run)


YES=[bit_column(i) for i in range(15)]
NO=[ALL^y for y in YES]


def first_cycle(red, vertices):
    for group in combinations(vertices,5):
        mask=sum(1<<v for v in group)
        if all((red[v]&mask).bit_count()==2 for v in group):
            return group
    raise AssertionError("no pentagon")


def audit(row):
    red,blue=adjacency(row)
    unused=list(range(42))
    cycles=[]
    for _ in range(3):
        group=first_cycle(red,unused)
        cycles.append(group)
        unused=[v for v in unused if v not in group]
    anchor=sum((list(c) for c in cycles),[])
    flags={}
    for col,graph,columns in [(1,red,YES),(0,blue,NO)]:
        for k in (3,4):
            matched=0
            for ids in combinations(range(15),k):
                if all(graph[anchor[i]]>>anchor[j]&1 for i,j in combinations(ids,2)):
                    block=ALL
                    for i in ids:
                        block &= columns[i]
                    matched |= block
            flags[col,k]=matched
    ok=ALL & ~(flags[0,4]|flags[1,4])
    repeats=ok & ~(flags[0,3]&flags[1,3])
    used=[sum(((red[v]>>old)&1)<<i for i,old in enumerate(anchor)) for v in unused]
    assert all(ok>>p&1 for p in used)
    return dict(cycles=cycles,one_vertex=ok.bit_count(),repeatable=repeats.bit_count(),
                used_distinct=len(set(used)))


if __name__=="__main__":
    for i,line in enumerate(Path(sys.argv[1]).read_bytes().splitlines(),1):
        print(json.dumps(dict(row=i,**audit(line))))
