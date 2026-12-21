"""Reproduce the catalogue clock with K41 cards and the bridge 1 <-> 124."""
import json
import sys
from pathlib import Path
from collections import defaultdict
from itertools import combinations
from bridge import ALL, decode, form, check

graphs=[decode(line) for line in Path(sys.argv[1]).read_text().splitlines()]
edges={}
cards=defaultdict(dict)
for i,g in enumerate(graphs,1):
    for v in range(42):
        cards[form(g,ALL^(1<<v))[0]][i]=v
for group in cards.values():
    for a,b in combinations(sorted(group),2):
        edges[a,b]=[group[a],group[b]]
assert len(edges)==1269
bridges=json.loads(Path(sys.argv[2]).read_text())
for w in bridges:
    assert check(graphs,w)==4
extra={tuple(sorted((w['source_line'],w['target_line']))) for w in bridges}
assert (1,124) in extra
full=set(edges)|extra
degree=lambda i: sum(i in pair for pair in full)
print('degree <= 1 even with all bridges:',[(i,degree(i)) for i in range(1,329) if degree(i)<=1])
edges[1,124]=None
adj=defaultdict(list)
for a,b in edges:
    adj[a].append(b)
    adj[b].append(a)
moves=[]
seen=set()
def step(a,b):
    card=edges[min(a,b),max(a,b)]
    if card and a>b: card=card[::-1]
    moves.append([a,b,card])
def visit(i):
    seen.add(i)
    for j in sorted(adj[i]):
        if j not in seen:
            step(i,j)
            visit(j)
            step(j,i)
visit(1)
assert len(seen)==328 and len(moves)==654
assert all(b==moves[(i+1)%len(moves)][0] for i,(a,b,_) in enumerate(moves))
assert moves[0][0]==moves[-1][1]==1
Path(sys.argv[3]).write_text(json.dumps(moves,separators=(',',':'))+'\n')
print('period',len(moves),'classes',len(seen),'first',moves[:4],'last',moves[-3:])
neighbours=lambda vertex:{b if a==vertex else a for a,b in full if vertex in (a,b)}
assert neighbours(192)=={191,193} and neighbours(193)=={192,194} and neighbours(194)=={191,193}
