"""Claude, 1.01.2027: najmniejsza liczba jednokolorowych czworek i pelnych trojkatow w dobrym grafie (5,5,n) z rachunku na parach (drugie pietro).
Pelny trojkat = 4 wspolni sasiedzi w swoim kolorze (maksimum). Liczba pelnych >= 4*M4-3*T. Zakresy krawedzi (4,5): granice_literatura.txt."""
import sys,numpy as np,pietro2 as P, scipy.optimize as so
from math import comb
for l in open('../zapas/granice_literatura.txt'):
    if l[0]!='#': r,a,b=map(int,l.split()); P.E[4,5,r]=(a,b)
org=P.linprog; CEL={}
def nowy(c,**k):
    M=len(c); c=np.zeros(M); n3=M-4; n4=n3-P.NK; q0,q1=P.KL[0],P.KL[63]
    w=CEL['w']
    c[n4+q0]=c[n4+q1]=w[0]; c[n3]=c[n3+3]=w[1]; CEL['n4']=(n4+q0,n4+q1,n3,n3+3)
    k['options']=dict(time_limit=500); return org(c,**k)
P.linprog=nowy
for n in map(int,sys.argv[1:]):
    for nazwa,w in (('min M4',(1,0)),('min 4M4-3T',(4,-3)),('max M4',(-1,0))):
        CEL['w']=w; r,t=P.sprawdz(5,5,n)
        if r.status==0: i=CEL['n4']; print('  ',nazwa,'=',round(r.fun,2),' M4=',round(r.x[i[0]]+r.x[i[1]],1),' T=',round(r.x[i[2]]+r.x[i[3]],1),flush=True)
