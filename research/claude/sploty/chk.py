import itertools, random
from tl import analyze, lk2
import tl
def multipartite(parts):
    V=[];c=0;lab=[]
    for i,p in enumerate(parts):
        for _ in range(p): lab.append(i)
    n=len(lab); return n,[(a,b) for a,b in itertools.combinations(range(n),2) if lab[a]!=lab[b]]
for parts in [(3,1,1,1,1),(3,3,1,1),(2,2,2,2),(3,3,2),(3,3,3),(2,2,2,1),(2,2,1,1,1),(4,4,1,1),(3,3,1),(2,2,2,2,1),(3,3,3,1),(4,4,4)]:
    n,E=multipartite(parts); r=analyze(n,E)
    # druga kontrola: losowe ułożenie ogólne (liczby całkowite)
    if r in (0,1):
        rs=[]
        for s in range(3):
            rnd=random.Random(s); P=[(rnd.randint(-10**6,10**6),rnd.randint(-10**6,10**6),rnd.randint(-10**6,10**6)) for _ in range(n)]
            tl.pos=lambda n,P=P:P
            rs.append(analyze(n,E))
        tl.pos=lambda n:[(t,t*t,t*t*t) for t in range(1,n+1)]
    else: rs=[]
    print('K'+str(parts), 'n=',n,'λ =',r,'losowe ułożenia:',rs)
