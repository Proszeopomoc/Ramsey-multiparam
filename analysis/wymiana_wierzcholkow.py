# Usun d wierzcholkow z grafu cyrkulantowego, dodaj a=d+1 nowych; SAT na krawedzie nowych.
import sys, time, itertools
from pysat.solvers import Cadical153
sys.path.insert(0,'analysis')
from dolozenie_wierzcholka import cliques, qr
def run(name,n,S,s,D,a,limit=None):
    keep=[v for v in range(n) if v not in D]; idx={v:i for i,v in enumerate(keep)}; m=len(keep)
    red=lambda i,j: i!=j and (keep[j]-keep[i])%n in S
    blue=lambda i,j: i!=j and (keep[j]-keep[i])%n not in S
    var={}
    def X(u,v):
        k=('x',u,v)
        if k not in var: var[k]=len(var)+1
        return var[k]
    def Y(u,w):
        k=('y',min(u,w),max(u,w))
        if k not in var: var[k]=len(var)+1
        return var[k]
    sol=Cadical153(); nc=0; t=time.time()
    for j in range(1,min(a,s)+1):
        Rq=cliques(m,red,s-j) if s-j>0 else [()]
        Bq=cliques(m,blue,s-j) if s-j>0 else [()]
        for U in itertools.combinations(range(a),j):
            pairs=list(itertools.combinations(U,2))
            for q in Rq: sol.add_clause([-Y(*p) for p in pairs]+[-X(u,v) for u in U for v in q]); nc+=1
            for q in Bq: sol.add_clause([Y(*p) for p in pairs]+[X(u,v) for u in U for v in q]); nc+=1
    ok=sol.solve()
    print(f"{name}: usun {len(D)} {sorted(D)}, dodaj {a} -> {m+a} wierzch.  klauzul {nc}: "
          f"{'ZNALEZIONO' if ok else 'NIEMOZLIWE'}  [{time.time()-t:.1f}s]",flush=True)
    return ok
C41={d for d in range(1,41) if min(d,41-d) in {2,3,4,6,7,9,10,11,15,16}}
if __name__=="__main__":
    which=sys.argv[1]
    if which=="41":
        import random; random.seed(1)
        for d in range(1,int(sys.argv[2])+1):
            Ds=[set(range(d))]+[set(random.sample(range(41),d)) for _ in range(3)]
            for D in Ds:
                if run("cyrk41",41,C41,5,D,d+1): break
    if which=="101":
        d=int(sys.argv[2]); run("Paley101",101,qr(101),6,set(range(d)),d+1)
