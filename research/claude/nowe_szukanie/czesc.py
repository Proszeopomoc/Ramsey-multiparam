# „Częściowy zegar”: na okręgu Z_n co najmniej k odległości jest „czystych” (wszystkie cięciwy tej długości mają jeden kolor s_d),
# a cięciwy pozostałych długości są dowolne. W tej przestrzeni leżą znane grafy (5,5,42): np. graf 255 ma 12 czystych odległości.
import sys, itertools
from pysat.card import CardEnc, EncType
n,k=int(sys.argv[1]),int(sys.argv[2]); h=n//2
S=lambda d:d; C=lambda d:h+d; c=2*h; E={}
for e in itertools.combinations(range(n),2): c+=1; E[e]=c
cl=[]
for (i,j),e in E.items():
    d=min(j-i,n-j+i); cl+=[[-C(d),-e,S(d)],[-C(d),e,-S(d)]]
for Q in itertools.combinations(range(n),5):
    vs=[E[p] for p in itertools.combinations(Q,2)]; cl.append([-v for v in vs]); cl.append(vs)
card=CardEnc.atleast(lits=[C(d) for d in range(1,h+1)],bound=k,top_id=c,encoding=EncType.seqcounter)
cl+=card.clauses
with open(sys.argv[3],'w') as f:
    f.write(f'p cnf {card.nv} {len(cl)}\n'); f.write(''.join(' '.join(map(str,x))+' 0\n' for x in cl))
