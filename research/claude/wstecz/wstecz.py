#!/usr/bin/env python3
"""Claude, 1.01.2027: tabela czytana wstecz. Dla kazdego rozwiazanego pola: hipotetyczny graf na R(s,t) wierzcholkach - zapas wierzcholka (c-1) i parzyste stopnie, ktore trzeba wykluczyc."""
R={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25,(5,5):43}
r=lambda a,b: b if a==2 else a if b==2 else R[min(a,b),max(a,b)]
for (s,t),n in R.items():
    a,b=r(s-1,t)-1,r(s,t-1)-1; st=[d for d in range(max(0,n-1-b),min(a,n-1)+1)]; par=[d for d in st if d%2==0] if n%2 else st
    k=sorted({min(d,n-1-d) for d in par}) if s==t else par
    print(f'({s},{t}) R={n} kara {a+b+2-n} zapas przy R wierzcholkach {a+b-(n-1)} | stopnie {st} | do wykluczenia {[(d,n-1-d) for d in k]} (czerwonych, niebieskich)')
