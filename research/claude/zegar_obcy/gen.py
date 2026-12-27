# „Zegar na m + o obcych”: wierzchołki 0..m-1 tworzą dokładny zegar (kolor zależy od odległości na okręgu m),
# o dodatkowych wierzchołków ma dowolne krawędzie. Szukamy kolorowania K_{m+o} bez jednokolorowej K5.
import sys, itertools
m,o=int(sys.argv[1]),int(sys.argv[2]); n=m+o; h=m//2
dist=lambda a,b:min((a-b)%m,(b-a)%m)
V={};c=h
for e in itertools.combinations(range(n),2):
    if e[1]<m: V[e]=dist(*e)
    else: c+=1;V[e]=c
cl=set()
for q in itertools.combinations(range(n),5):
    vs=frozenset(V[p] for p in itertools.combinations(q,2))
    cl.add(vs)
out=[[1]]  # symetria zamiany kolorów: odległość 1 czerwona
for s in cl: out.append([-v for v in s]); out.append(list(s))
with open(sys.argv[3],'w') as f:
    f.write(f'p cnf {c} {len(out)}\n'); f.write(''.join(' '.join(map(str,x))+' 0\n' for x in out))
print(n,'zmiennych',c,'klauzul',len(out))
