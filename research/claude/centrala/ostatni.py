# Telefonistka z planem: graf (5,5,42) jest już cały połączony. Przychodzi 43. abonent z 42 rozmowami.
# Ile najwięcej z nich da się połączyć bez jednokolorowej K5? (MaxSAT, dokładnie)
import networkx as nx, itertools, collections
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF
L=[l.strip() for l in open('/home/claude/ramsey-multiparam/data/r55_42some.g6','rb') if l.strip()]
wyn=collections.Counter()
for idx,s in enumerate(L):
    G=nx.from_graph6_bytes(s); H=nx.complement(G); n=42
    R=lambda i:i+1; B=lambda i:i+43
    w=WCNF()
    for i in range(n): w.append([-R(i),-B(i)])
    for q in nx.enumerate_all_cliques(G):
        if len(q)==4: w.append([-R(i) for i in q])
        if len(q)>4: break
    for q in nx.enumerate_all_cliques(H):
        if len(q)==4: w.append([-B(i) for i in q])
        if len(q)>4: break
    for i in range(n): w.append([R(i),B(i)],weight=1)
    with RC2(w) as rc: rc.compute(); k=42-rc.cost
    wyn[k]+=1
print('najwięcej połączonych rozmów 43. abonenta (z 42):',dict(sorted(wyn.items())))
