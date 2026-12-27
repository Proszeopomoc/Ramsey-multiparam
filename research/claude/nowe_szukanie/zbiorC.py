# Częściowy zegar z USTALONYM zbiorem czystych odległości C (kolory s_d dowolne), reszta cięciw dowolna.
import sys, itertools
n=int(sys.argv[1]); Cset=[int(x) for x in sys.argv[2].split(',')]; h=n//2
E={}; c=h
for e in itertools.combinations(range(n),2): c+=1; E[e]=c
cl=[]
for (i,j),e in E.items():
    d=min(j-i,n-j+i)
    if d in Cset: cl+=[[-e,d],[e,-d]]
for Q in itertools.combinations(range(n),5):
    vs=[E[p] for p in itertools.combinations(Q,2)]; cl.append([-v for v in vs]); cl.append(vs)
cl.append([Cset[0]])   # symetria zamiany kolorów
open(sys.argv[3],'w').write(f'p cnf {c} {len(cl)}\n'+''.join(' '.join(map(str,x))+' 0\n' for x in cl))
