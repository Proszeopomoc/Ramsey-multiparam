# Łańcuch z błędami: t_d = kolor odległości d, f_e = „błąd” na krawędzi e, x_e = t_|i-j| XOR f_e.
# Warunki: brak jednokolorowej K5 w x, co najwyżej k błędów. t_1 = czerwony (symetria zamiany kolorów).
import sys, itertools
from pysat.card import CardEnc, EncType
n,k=int(sys.argv[1]),int(sys.argv[2])
T=lambda d:d                      # 1..n-1
E={};c=n-1
for i in range(n):
    for j in range(i+1,n): c+=1;E[(i,j)]=c
F={e:v+len(E) for e,v in E.items()}
top=max(F.values())
cl=[[1]]
for (i,j),x in E.items():
    t=T(j-i);f=F[(i,j)]
    cl+=[[-x,t,f],[-x,-t,-f],[x,-t,f],[x,t,-f]]
for q in itertools.combinations(range(n),5):
    vs=[E[p] for p in itertools.combinations(q,2)]
    cl.append([-v for v in vs]);cl.append(vs)
card=CardEnc.atmost(lits=list(F.values()),bound=k,top_id=top,encoding=EncType.seqcounter if k>0 else EncType.pairwise) if k>0 else None
if k==0: cl+=[[-f] for f in F.values()]
else: cl+=card.clauses; top=max(top,card.nv)
with open(sys.argv[3],'w') as o:
    o.write(f'p cnf {top} {len(cl)}\n'); o.write(''.join(' '.join(map(str,c))+' 0\n' for c in cl))
