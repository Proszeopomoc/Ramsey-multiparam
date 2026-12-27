import networkx as nx, numpy as np, itertools
from math import comb
# 1) sprawdzenie tożsamości Angeltveita–McKaya na znanym grafie (n=42)
G=nx.from_graph6_bytes(open('/home/claude/ramsey-multiparam/data/r55_42some.g6','rb').readline().strip()); n=42
s=0
for v in G:
    N=set(G[v]); M=set(G)-N-{v}; d=len(N)
    s+=G.subgraph(M).number_of_edges()-G.subgraph(N).number_of_edges()-0.5*d*(n-2*d)
print('tożsamość na grafie (5,5,42): suma =',s)
# 2) test liczenia dla n = 43..49 przy znanych granicach e(4,5,m), E(4,5,m)
e={17:41,18:48,19:56,20:66,21:75,22:86,23:98,24:116}          # dolne granice (McKay–Radziszowski; e(24) dokładne)
E={17:81,18:90,19:97,20:105,21:107,22:114,23:122,24:132}       # górne granice (E(21..24) dokładne wg Angeltveit–McKay)
for n in range(43,50):
    ok=[]
    for d in range(n-1-24,25):
        k=n-1-d
        if d not in e or k not in e: continue
        L=comb(k,2)-0.5*d*(n-2*d)      # = e(G_v)+e(G'_v)
        lo=e[d]+e[k]; hi=E[d]+E[k]
        ok.append((d,L,lo,hi,lo<=L<=hi))
    mx=max(L-lo for d,L,lo,hi,_ in ok); mn=min(L-hi for d,L,lo,hi,_ in ok)
    feas= mx>=0 and mn<=0
    print(f'n={n}: stopnie {[d for d,*_,f in ok]} | wymagane vs zakres: '+', '.join(f'd={d}: {L:.1f} w [{lo},{hi}]' for d,L,lo,hi,_ in ok)+f' | {"MOŻLIWE" if feas else "SPRZECZNOŚĆ"}')
