# SAT: graf (s,s) na n=2h wierzcholkach z inwolucja bez punktow stalych sigma(v)=v+h mod n.
# Krawedzie w jednej orbicie {e, sigma(e)} maja jedna zmienna. Pelne kodowanie wszystkich K_s.
import sys, time, itertools
from pysat.solvers import Cadical153
n=int(sys.argv[1]); s=int(sys.argv[2]); h=n//2; TL=float(sys.argv[3]) if len(sys.argv)>3 else 500
sig=lambda v:(v+h)%n
var={}
def E(i,j):
    a=tuple(sorted((i,j))); b=tuple(sorted((sig(i),sig(j))))
    k=min(a,b)
    if k not in var: var[k]=len(var)+1
    return var[k]
for i in range(n):
    for j in range(i+1,n): E(i,j)
t=time.time(); sol=Cadical153(); seen=set(); nc=0
for Q in itertools.combinations(range(n),s):
    vs=sorted({E(a,b) for a,b in itertools.combinations(Q,2)})
    key=tuple(vs)
    if key in seen: continue
    seen.add(key); sol.add_clause([-v for v in vs]); sol.add_clause(list(vs)); nc+=2
sol.add_clause([E(0,1)])  # lamanie symetrii kolorow
DMIN=int(sys.argv[4]) if len(sys.argv)>4 else 0; DMAX=int(sys.argv[5]) if len(sys.argv)>5 else n
if DMIN>0 or DMAX<n:
    from pysat.card import CardEnc, EncType
    top=len(var)
    for v in range(h):
        lits=[E(v,u) for u in range(n) if u!=v]
        for cnf in (CardEnc.atleast(lits,bound=DMIN,top_id=top,encoding=EncType.seqcounter),):
            top=max(top,cnf.nv); [sol.add_clause(c) for c in cnf.clauses]
        cnf=CardEnc.atmost(lits,bound=DMAX,top_id=top,encoding=EncType.seqcounter); top=max(top,cnf.nv); [sol.add_clause(c) for c in cnf.clauses]
print(f"n={n} s={s}: zmiennych {len(var)}, klauzul {nc}, kodowanie {time.time()-t:.0f}s",flush=True)
t=time.time(); r=sol.solve()
print("wynik:", {True:"ZNALEZIONO",False:"NIEMOZLIWE",None:"limit czasu"}[r], f"[{time.time()-t:.0f}s]",flush=True)
if r:
    m=set(v for v in sol.get_model() if 0<v<=len(var))
    A=[[1 if i!=j and E(i,j) in m else 0 for j in range(n)] for i in range(n)]
    def cl(A,k):
        N=[sum(1<<j for j in range(n) if A[i][j]) for i in range(n)]
        def rec(c,P):
            if c==k: return True
            while P:
                v=P.bit_length()-1; P&=~(1<<v)
                if rec(c+1,P&N[v]&((1<<v)-1)): return True
            return False
        return rec(0,(1<<n)-1)
    B=[[0 if i==j else 1-A[i][j] for j in range(n)] for i in range(n)]
    print("niezalezna kontrola: czerwona K%d:"%s, cl(A,s), " niebieska K%d:"%s, cl(B,s))
    open(f'results/lustro_{n}_{s}.adj','w').write("\n".join("".join(map(str,r)) for r in A))
