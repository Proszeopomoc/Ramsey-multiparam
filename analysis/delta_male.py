# Dokladne Delta(s,t) = min po grafach krytycznych i po sasiedztwach nowego wierzcholka
#   [#czerwonych K_{s-1} w N + #niebieskich K_{t-1} poza N]   (definicja ze starego repo)
import sys
sys.path.insert(0,'analysis')
from pierwsze_grafy import g6
from dolozenie_wierzcholka import cliques
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
def circ(n,S): return [[1 if i!=j and min((i-j)%n,(j-i)%n) in S else 0 for j in range(n)] for i in range(n)]
cases=[((3,3),[circ(5,{1})]),((3,4),'r34_8'),((3,5),'r35_13'),((4,4),'r44_17'),((3,6),'r36_17'),((3,7),'r37_22'),((3,9),'r39_35')]
for (s,t),src in cases:
    Gs=src if isinstance(src,list) else [g6(l) for l in open(f'data/{src}.g6') if l.strip()]
    best=None; per=[]
    for A in Gs:
        n=len(A); w=WCNF()
        for q in cliques(n,lambda i,j:A[i][j]==1,s-1): w.append([-(v+1) for v in q],weight=1)
        for q in cliques(n,lambda i,j:i!=j and A[i][j]==0,t-1): w.append([(v+1) for v in q],weight=1)
        rc=RC2(w); rc.compute(); per.append(rc.cost)
    print(f"({s},{t}) n={len(Gs[0])}: Delta = {min(per)}   (po grafach: min {min(per)}, max {max(per)}, grafow {len(per)})",flush=True)
