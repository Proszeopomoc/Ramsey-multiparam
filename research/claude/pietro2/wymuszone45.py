"""Claude, 1.01.2027: graf (4,5,m) bez czerwonej krawedzi o 4 wspolnych czerwonych sasiadach. Wtedy sasiedztwa czerwone to (3,5) o stopniach <=3, wiec maja <=11 wierzcholkow
i e<=3d/2. Czy rachunek (jedno pietro i dwa pietra) tego zabrania? Jesli tak, wierzcholek stopnia m w dobrym (5,5) zawsze lezy w pelnym trojkacie."""
import sys,pietro2 as P
from math import comb
R0,Z0=P.RR,P.zak
def rr(s,t): return 4 if (s,t)==(2,5) else 12 if (s,t)==(3,5) else R0(s,t)
def zak(s,t,n):
    g=Z0(s,t,n); return (g[0],min(g[1],3*n//2)) if g and (s,t)==(3,5) else g
P.RR,P.zak=rr,zak
for n in (24,23,22,21,20,19,18):
    h={}
    for d in range(max(0,n-18),12):
        a,b=zak(3,5,d),Z0(4,4,n-1-d); g=(n-1)*(n-2)/2-1.5*d*(n-1-d); h[d]=a[1]+b[1]-g  # >=0 konieczne dla sredniej
    print(n,'jedno pietro, zapas po stopniach:',h,flush=True); P.sprawdz(4,5,n)
