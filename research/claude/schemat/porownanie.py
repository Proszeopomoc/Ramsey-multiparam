#!/usr/bin/env python3
"""Claude, 1.01.2027: czy schemat obciazenia przewiduje lepiej niz inne proste modele? Kazde pole ukrywane po kolei (model dopasowany do pozostalych 8)."""
import io,contextlib,itertools,random
from math import comb,log,exp,lgamma
import numpy as np
with contextlib.redirect_stdout(io.StringIO()): from obciazenie import R,G,L,n_z
K=list(R)
def erdos(s,t): # najwieksze n z min_p C(n,s)p^C(s,2)+C(n,t)(1-p)^C(t,2) < 1 (ciagle)
    lc=lambda n,k:lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
    a,b=float(max(s,t)),1e6
    for _ in range(80):
        m=(a+b)/2; v=min(exp(min(50,lc(m,s)+s*(s-1)/2*log(p)))+exp(min(50,lc(m,t)+t*(t-1)/2*log(1-p))) for p in (i/200 for i in range(1,200)))
        if v<1:a=m
        else:b=m
    return a
P={k:comb(sum(k)-2,k[0]-1) for k in K}; Er={k:erdos(*k) for k in K}
def pot(X): # R = a X^b  (2 liczby)
    def f(tr,k): A=np.polyfit([log(X(q)) for q in tr],[log(R[q]) for q in tr],1); return exp(np.polyval(A,log(X(k))))
    return f
def stala(X): return lambda tr,k: X(k)*exp(np.mean([log(R[q]/X(q)) for q in tr]))
lam={k:L(*k,R[k]-1)[0] for k in K}
def obc(tr,k): return n_z(*k,np.mean([lam[q] for q in tr]))+1
def obc2(tr,k): # obciazenie rosnie z log n (2 liczby)
    A=np.polyfit([log(R[q]) for q in tr],[lam[q] for q in tr],1); r=20.
    for _ in range(200): r=.5*r+.5*(n_z(*k,np.polyval(A,log(r)))+1)
    return r
M={'obciazenie, 1 liczba':obc,'obciazenie rosnace, 2 liczby':obc2,'dwumian x stala':stala(lambda k:comb(sum(k)-2,k[0]-1)),'dwumian do potegi, 2 liczby':pot(lambda k:P.get(k) or comb(sum(k)-2,k[0]-1)),'Erdos x stala':stala(lambda k:Er.get(k) or erdos(*k)),'suma sasiadow x stala':stala(lambda k:sum((max(q) if min(q)==2 else R[tuple(sorted(q))]) for q in ((k[0]-1,k[1]),(k[0],k[1]-1))))}
pr=lambda k:sum((max(q) if min(q)==2 else R[tuple(sorted(q))]) for q in ((k[0]-1,k[1]),(k[0],k[1]-1)))
print('model | przewidywania (3,3)..(4,5) | sredni blad % | trafien po zaokragleniu | trafionych kar')
for n,f in M.items():
    v=[f([q for q in K if q!=k],k) for k in K]; print(n,'|',[round(x,1) for x in v],'|',round(100*np.mean([abs(x/R[k]-1) for x,k in zip(v,K)]),1),'|',sum(round(x)==R[k] for x,k in zip(v,K)),'z 9')
print('prawda',list(R.values()))
print('\npola nieznane: wszystkie 9 pol uzyte; przewidziane R')
for n in ('obciazenie, 1 liczba','obciazenie rosnace, 2 liczby'):
    ok=0;il=0;zl=[]
    for k in sorted(G):
        if k in R: continue
        x=M[n](K,k); z=G[k][0]-.5<=x<=G[k][1]+.5; ok+=z; il+=1
        if not z: zl.append((k,round(x),G[k]))
    print(n,'| (5,5)',round(M[n](K,(5,5)),1),'(3,10)',round(M[n](K,(3,10)),1),'(4,6)',round(M[n](K,(4,6)),1),'(5,6)',round(M[n](K,(5,6)),1),'(6,6)',round(M[n](K,(6,6)),1),'| w granicach',ok,'z',il,'| poza (poczatek):',zl[:9])
print('\nobciazenie wzdluz wiersza 3 na znanych granicach (od-do):',{t:(round(L(3,t,G[3,t][0]-1)[0],2),round(L(3,t,G[3,t][1]-1)[0],2)) for t in range(10,21)})
print('przekatna:',{k:(round(L(k,k,G[k,k][0]-1)[0],2),round(L(k,k,G[k,k][1]-1)[0],2)) for k in range(5,11)})
