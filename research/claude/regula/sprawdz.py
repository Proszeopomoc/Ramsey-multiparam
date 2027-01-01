#!/usr/bin/env python3
"""Claude, 1.01.2027: niezalezne sprawdzenie trzech regul + test na danych, ktorych szukanie nie widzialo.
Poza proba: R(3,k) <= (k-1)/f(k-1) (Shearer 1983); przyrost R(s,t) >= R(s,t-1)+2s-3 (Burr, Erdos, Faudree, Schelp 1989)."""
from math import log
REG={'A':lambda p,q,d,a,b,u,v,w,S:(d-(a+a*(v//a)))+(p-S)//(b-q*v),
'B':lambda p,q,d,a,b,u,v,w,S:(q*d)//(b*(a+v))+(a//d+3//(S-b)),
'C':lambda p,q,d,a,b,u,v,w,S:(d-(a+3*(v//3)))+(p-S)//(b-q*v)}
ZN={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25}
G={}
for l in open('granice.txt'): a,b,x,y=map(int,l.split()); G[a,b]=(x,y)
def plansza(f,N,wiersze=None):
    R={};P={}
    r=lambda i,j:1 if min(i,j)==1 else max(i,j) if min(i,j)==2 else R[min(i,j),max(i,j)]
    k=lambda i,j:0 if min(i,j)<3 else P[min(i,j),max(i,j)]
    for s in range(3,(wiersze or N)+1):
        for t in range(s,N+1):
            x,y=(r(s-1,t),k(s-1,t)),(r(s,t-1),k(s,t-1)); x,y=(y,x) if x[0]>y[0] else (x,y)
            S=sum(k(i,j) for i in range(3,s+1) for j in range(3,t+1) if (i,j)!=(s,t) and (i,j)!=(t,s))
            try: c=f(x[0],y[0],r(s-1,t-1),s,t,x[1],y[1],k(s-1,t-1),S)
            except ZeroDivisionError: return R,P,(s,t)
            R[s,t]=x[0]+y[0]-c; P[s,t]=c
    return R,P,None
for n,f in REG.items():
    R,P,e=plansza(f,20); print('\nREGULA',n,'| dzielenie przez 0:',e)
    print('  znane 9 z 9:',all(R[k]==v for k,v in ZN.items()),'| granice do 20 naruszone:',[k for k in G if k in R and not G[k][0]<=R[k]<=G[k][1]])
    print('  przekatna',[R[s,s] for s in range(3,13)]); print('  kary wiersz 3:',[P[3,t] for t in range(3,21)]); print('  kary wiersz 4:',[P[4,t] for t in range(4,21)]); print('  kary wiersz 5:',[P[5,t] for t in range(5,17)])
    zl=[((s,t),R[s,t]-R[s,t-1],2*s-3) for s in range(3,21) for t in range(s+1,21) if R[s,t]-R[s,t-1]<2*s-3]; print('  za maly przyrost (sprzeczne z tw. BEFS):',zl[:6],'ile',len(zl))
    Q,_,e=plansza(f,60,3); print('  dziel. przez 0 w wierszu 3 do 60:',e)
    sh=lambda m:(m-1)/(((m-1)*log(m-1)-(m-1)+1)/(m-2)**2)
    print('  wiersz 3 pierwsze t lamiace gorna granice Shearera:',next(((t,Q[3,t],round(sh(t))) for t in range(4,61) if (3,t) in Q and Q[3,t]>sh(t)+1),None))
