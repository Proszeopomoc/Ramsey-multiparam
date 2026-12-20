# Dolozenie jednego wierzcholka v do grafu cyrkulantowego (s,s): szukamy sasiedztwa N (czerwonego)
# takiego, ze N nie zawiera czerwonej K_{s-1}, a dopelnienie N nie zawiera niebieskiej K_{s-1}.
# Rownowazne SAT: kazda czerwona K_{s-1} ma wierzcholek poza N, kazda niebieska ma wierzcholek w N.
import sys, time
from pysat.solvers import Cadical153
def cliques(n, adj, k):
    N=[sum(1<<j for j in range(n) if adj(i,j)) for i in range(n)]; out=[]
    def rec(c,P):
        if len(c)==k: out.append(tuple(c)); return
        while P:
            v=P.bit_length()-1; P&=~(1<<v)
            rec(c+[v], P & N[v] & ((1<<v)-1))
    rec([], (1<<n)-1); return out
def extend(name,n,S,s):
    red=lambda i,j: i!=j and (j-i)%n in S
    blue=lambda i,j: i!=j and (j-i)%n not in S
    t=time.time()
    R=cliques(n,red,s-1); B=cliques(n,blue,s-1)
    assert not cliques(n,red,s) and not cliques(n,blue,s), "graf wejsciowy zly"
    sol=Cadical153()
    for q in R: sol.add_clause([-(v+1) for v in q])
    for q in B: sol.add_clause([(v+1) for v in q])
    ok=sol.solve()
    res=f"{name}: n={n} -> {n+1}  czerwonych K{s-1}: {len(R)}  niebieskich K{s-1}: {len(B)}  "
    if ok:
        m=sol.get_model(); Nset=[v-1 for v in m if v>0 and v<=n]
        res+=f"ZNALEZIONO sasiedztwo |N|={len(Nset)}: {Nset}"
    else: res+="NIEMOZLIWE (SAT: UNSAT)"
    print(res+f"   [{time.time()-t:.1f}s]",flush=True)
def qr(p): return {(i*i)%p for i in range(1,p)}
if __name__=="__main__":
  extend("Paley 5 (3,3) kontrola, R=6", 5, qr(5), 3)
  extend("Paley 17 (4,4) kontrola, R=18", 17, qr(17), 4)
  extend("cyrkulant 41 (5,5) -> 42", 41, {d for d in range(1,41) if min(d,41-d) in {2,3,4,6,7,9,10,11,15,16}}, 5)
  extend("Paley 101 (6,6) -> 102", 101, qr(101), 6)
