#!/usr/bin/env python3
"""Claude, 1.01.2027: mocniejsza granica dla KAZDEGO dobrego grafu na 42 wierzcholkach (metoda M. Machury i GPT + liczenie trojkatow i czworek).
Nowe skladniki: (1) tozsamosc Goodmana wymusza trojkaty jednego koloru; (2) min liczba krawedzi w grafach (3,5,m) wymusza czworki K4;
(3) wszystkie rozmiary licza sie przy tym samym srednim stopniu, nie kazdy przy innym; (4) sredni stopien w sasiedztwach jest zwiazany z (1) (mnoznik Lagrange'a)."""
import io,contextlib,numpy as np,sys
from math import comb
from scipy.optimize import linprog
with contextlib.redirect_stdout(io.StringIO()): import prawdziwe; from prawdziwe import f,f0; from granica_gpt import r,rodz
g=[min(sum(bin(x).count('1') for x in a)//2 for a in rodz(5,m)) for m in range(14)]
def otocz(x): # wypukle od dolu
    b=0
    for i in range(14):
        for j in range(i+1,14):
            if i<=x<=j: b=max(b,0)
    return min(g[i]+(g[j]-g[i])*(x-i)/(j-i) if j>i else g[i] for i in range(14) for j in range(i,14) if i<=x<=j)
T=comb(42,3)-42*21*20//2; sr=3*T/861; M4=-(-861*otocz(sr)//6)
print('trojkatow jednego koloru >=',T,', srednio na krawedz',round(sr,3),', czworek jednego koloru >=',M4)
KR=0.25
def profile(d):
    """host (4,5,d): dla przedzialu sredniego czerwonego stopnia m gorne granice N_k zbiorow typu (3,4), k=0..8"""
    lo,hi=max(0,d-18),min(d-1,13); ms=list(range(lo,hi+1))
    h=[[0]*len(ms)]+[[sum(f(2,4,m,j)*f(3,3,d-1-m,k-1-j) for j in range(k)) for m in ms] for k in range(1,9)]
    L=len(ms); nz=L+9; A=[];b=[]
    def le(row,rh): A.append(row);b.append(rh)
    for k in range(1,9):
        w=[0]*nz; w[L+k]=1
        for i in range(L): w[i]=-d*h[k][i]/k
        le(w,0)
        for j in range(1,k): w=[0]*nz; w[L+k]=1; w[L+j]=-comb(d-j,k-j)/comb(k,j); le(w,0)
    w=[0]*nz; w[L+3]=1
    for i,m in enumerate(ms): w[i]=d*g[m]/3
    le(w,comb(d,3))
    w=[0]*nz; w[L+4]=1
    for i,m in enumerate(ms): w[i]=max(0,d-7.5)*d*g[m]/3
    le(w,comb(d,4))
    out=[]; x=lo
    while x<hi or (x==lo==hi):
        y=min(hi,x+KR); B=[ms_ for ms_ in ms]; U=[1.0]
        A2=A+[[m for m in ms]+[0]*9,[-m for m in ms]+[0]*9]; b2=b+[y,-x]
        for k in range(1,9):
            c=[0]*nz; c[L+k]=-1
            q=linprog(c,A_ub=A2,b_ub=b2,A_eq=[[1]*L+[0]*9],b_eq=[1],bounds=[(0,None)]*L+[(0,comb(d,k)) for k in range(9)],method='highs')
            assert q.status==0,(d,x,k,q.message); U.append(-q.fun*(1+1e-9)+1e-6)
        out.append((x,y,np.array(U)))
        if x==hi: break
        x=y
    return out
P={d:profile(d) for d in range(17,25)}
def gora(k,mu): # max po (d,mA,mB) z kara mu za sredni stopien
    best=-1
    for d in range(17,25):
        for xa,ya,UA in P[d]:
            for xb,yb,UB in P[41-d]:
                v=sum(UA[i]*UB[k-1-i] for i in range(max(0,k-9),min(8,k-1)+1)); w=v+mu*(d*ya+(41-d)*yb+3*d*(41-d)-1640); best=max(best,w)
    return best
N=[1,42,861,comb(42,3),comb(42,4)-M4]; bez=N[:]
for k in range(5,18):
    b0=gora(k,0); 
    # szukanie najlepszego mnoznika (funkcja wypukla)
    a,c=0.0,b0/50
    for _ in range(26):
        p,q=a+(c-a)/3,c-(c-a)/3
        if gora(k,p)<gora(k,q): c=q
        else: a=p
    b1=min(b0,gora(k,(a+c)/2))
    kap=min(N[j]*comb(42-j,k-j)/comb(k,j) for j in range(1,k)); kp=min(bez[j]*comb(42-j,k-j)/comb(k,j) for j in range(1,k))
    N.append(int(min(kap,42*b1/k,f(4,4,42,k)))); bez.append(int(min(kp,42*b0/k,f(4,4,42,k)))); print(k,'GPT',f0(4,4,42,k),'| teraz',N[-1],flush=True)
S0=sum(f0(4,4,42,k) for k in range(18)); print('SUMA GPT',S0,'| bez mnoznika',sum(bez),'| TERAZ',sum(N),'| razy mniej',round(S0/sum(N),2),'| bitow',round(np.log2(S0),2),'->',round(np.log2(sum(N)),2))
