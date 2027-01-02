"""(4,5,n) ze szkieletem: pelna krawedz u,v i 4 wspolnych (wymuszona dla n>=23). Reszta posortowana wg ciagow 0/1. Czy solver zamyka 30..25? kontrola: 24 ma wyjsc 'istnieje'."""
import sys,time
from itertools import combinations as C
from pysat.solvers import Cadical153
from pysat.card import CardEnc,EncType
def f(n):
    k=0;v={}
    for p in C(range(n),2):k+=1;v[p]=k
    e=lambda a,b:v[min(a,b),max(a,b)];K=[]
    for S in C(range(n),4):K.append([-v[p] for p in C(S,2)])
    for S in C(range(n),5):K.append([v[p] for p in C(S,2)])
    for i,j in C(range(6),2):K.append([e(i,j)] if i<2 else [-e(i,j)])
    for x in range(6,n):K.append([-e(0,x),-e(1,x)])
    for i in range(n): # stopnie: czerwony<=13, niebieski<=17
        L=[e(i,j) for j in range(n) if j!=i]
        for lit,g in ((L,13),([-y for y in L],17)):
            if len(lit)>g:c=CardEnc.atmost(lit,g,top_id=k,encoding=EncType.seqcounter);k=max(k,c.nv);K+=c.clauses
    for x in range(6,n-1): # ciagi niemalejaco
        pr=None
        for i in range(6):
            a,b=e(i,x),e(i,x+1);z=[-pr] if pr else [];K.append(z+[-a,b]);k+=1;K.append(z+[a,b,k]);K.append(z+[-a,-b,k]);pr=k
    s=Cadical153(bootstrap_with=K);t=time.time();r=s.solve();print(n,'istnieje' if r else 'NIE MA',f'{time.time()-t:.0f}s',flush=True)
f(int(sys.argv[1]))
