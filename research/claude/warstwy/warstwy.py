"""Claude, 2.01.2027 (hipoteza M. Machury: skok rzedu macierzy 4->5->6 bierze sie z limitow zakazanych ukladow 0/1). """
from fractions import Fraction as Fr
import glob,gzip,numpy as np
from itertools import combinations as C
R={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25,(5,5):43}
def t(a,b):
    a,b=min(a,b),max(a,b); return 1 if a==1 else b if a==2 else R[a,b]
M=[[Fr(t(a,b)) for b in range(1,6)] for a in range(1,6)]
print('WARSTWY (eliminacja):')
K=M; i=0
while len(K)>1:
    p=K[0][0]; print(f' krok {i+1}: skladnik {[str(x) for x in K[0]]}, dzielnik {p}'); K=[[K[a][b]-K[a][0]*K[0][b]/p for b in range(1,len(K))] for a in range(1,len(K))]; i+=1
    print('   zostaje',[[str(x) for x in r] for r in K])
G={tuple(map(int,l.split()[:2])):tuple(map(int,l.split()[2:4])) for l in open('../schemat/granice.txt')}
def g(a,b):
    a,b=min(a,b),max(a,b); return (t(a,b),)*2 if a<3 or (a,b) in R else G.get((a,b))
print('TEST: jesli piaty wiersz nie wnosi nowego wymiaru (x=43), to 2R(5,t)=4-11t+8R(3,t)+R(4,t):')
for k in range(3,16):
    a,b,c=g(3,k),g(4,k),g(5,k)
    if a and b and c:
        lo,hi=(4-11*k+8*a[0]+b[0])/2,(4-11*k+8*a[1]+b[1])/2; print(f'  t={k}: wychodzi {lo:g}..{hi:g}, znane {c}','ZGODNE' if lo<=c[1] and hi>=c[0] else 'SPRZECZNE')
print('   to samo dla wiersza 4 (gdyby skok nie nastapil przy 4): R(4,t)=a+bt+cR(3,t) z t=1,2,3 daje R(4,4)=14, prawda 18')
# nasycenie limitow w najwiekszych grafach
def cz(l):
    n=ord(l[0])-63;b=[(ord(c)-63)>>(5-i)&1 for c in l[1:] for i in range(6)];A=np.zeros((n,n),int);k=0
    for j in range(1,n):
        for i in range(j):A[i,j]=A[j,i]=b[k];k+=1
    return A
def czyt(p): return [cz(l) for l in (gzip.open(p,'rt') if p.endswith('gz') else open(p)).read().split()]
def klika(A,k):
    return any(all(A[a,b] for a,b in C(S,2)) for S in C(range(len(A)),k))
def maks(A,k): # najwiecej wspolnych sasiadow k wierzcholkow parami polaczonych
    n=len(A);best=-1
    def go(S,cand,wsp):
        nonlocal best
        if len(S)==k: best=max(best,int(wsp.sum()));return
        for v in np.nonzero(cand)[0]: go(S+[v],cand*A[v]*(np.arange(n)>v),wsp*A[v])
    go([],np.ones(n,int),np.ones(n,int));return best
D='../../../data/'
zb={(3,3):[np.array([[int((i-j)%5 in(1,4)) for j in range(5)] for i in range(5)])],(4,4):czyt(D+'mckay/r44_17.g6'),(3,4):czyt(D+'mckay/r34_8.g6'),(3,5):czyt(D+'mckay/r35_13.g6'),(4,5):czyt(D+'r45_24.g6.gz')[::3500],(5,5):czyt(D+'r55_42some.g6')[::12]}
print('NASYCENIE: najwiecej kolumn jednego koloru dla 1,2,3 wierszy / limit z tabeli; przedzial po grafach')
for (s,u),L in zb.items():
    o={}
    for A in L:
        if klika(A,s): A=1-A-np.eye(len(A),dtype=int)
        B=1-A-np.eye(len(A),dtype=int)
        for nz,X,(p,q) in (('cz',A,(s,u)),('nb',B,(u,s))):
            for k in range(1,min(p-1,3)+1):
                if p-k>=1: o.setdefault((nz,k,t(p-k,q)-1),set()).add(maks(X,k))
    print(f'  ({s},{u}) kara {t(s-1,u)+t(s,u-1)-t(s,u)}:',', '.join(f'{nz}{k}: {min(v)}-{max(v)}/{lim}' for (nz,k,lim),v in o.items()))
