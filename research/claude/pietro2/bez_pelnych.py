"""Claude, 1.01.2027: zakladamy, ze dobry graf (5,5,n) NIE ma pelnego trojkata. Wtedy w kazdym polu (3,5) pary stopien <=3, czyli krawedzi <= 3a/2,
a z minimow e(3,5,12)=20>18, e(3,5,13)=26>19 wynika a<=11. Pytanie: od jakiego n rachunek na parach tego zabrania."""
import sys,pietro2 as P
for l in open('../zapas/granice_literatura.txt'):
    if l[0]!='#': r,a,b=map(int,l.split()); P.E[4,5,r]=(a,b)
print('e(3,5,a):',{a:P.zak(3,5,a) for a in range(9,14)})
R0,Z0=P.RR,P.zak
P.RR=lambda s,t: 12 if (s,t) in ((3,5),(5,3)) else R0(s,t)
def zak(s,t,n):
    g=Z0(s,t,n)
    if g and (s,t)==(3,5): return (g[0],min(g[1],3*n//2))
    if g and (s,t)==(5,3): return (max(g[0],n*(n-1)//2-3*n//2),g[1])
    return g
for n in map(int,sys.argv[1:]):
    P.RR,P.zak=R0,Z0; print('zwykly:',end=' ',flush=True); P.sprawdz(5,5,n,lim=150)
    P.RR=lambda s,t: 12 if (s,t) in ((3,5),(5,3)) else R0(s,t); P.zak=zak; print('bez pelnych trojkatow:',end=' ',flush=True); P.sprawdz(5,5,n,lim=150)
