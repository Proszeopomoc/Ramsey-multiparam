#!/usr/bin/env python3
"""Claude, 1.01.2027: czy samo liczenie (wszystkie tozsamosci liniowe na podgrafach do K wierzcholkow w A i B, rozdzielne miedzy A i B) wyklucza graf (4,5) na n? Listy (3,5) i (4,4) pelne; LP z generowaniem kolumn."""
import sys,numpy as np,random,subprocess
from scipy.optimize import linprog
from itertools import combinations
def rozw(d,F,K,n,bok): # cechy wierzcholka z jednej strony; F: wiersze 15 cech
    r=len(F); o=[]
    for i in range(0,K-1): o.append(F[:,0]*float(d)**i)            # e * d^i
    for i in range(0,K-2): o+= [F[:,j]*float(d)**i for j in (2,3)]  # trojki z 2 i 3 krawedziami
    if K>=4: o+=[F[:,j].astype(float) for j in range(4,15)]
    return np.array(o).T
def cechy_g6(L):
    import tempfile,os
    p=subprocess.run(['/tmp/cechy1'],input='\n'.join(L)+'\n',capture_output=True,text=True).stdout.split('\n'); return [list(map(int,x.split())) for x in p if x]
def enc(n,a):
    b=[int(a[i][j]) for j in range(1,n) for i in range(j)]; b+=[0]*(-len(b)%6); return chr(63+n)+''.join(chr(63+int(''.join(map(str,b[i:i+6])),2)) for i in range(0,len(b),6))
def tozsamosci(n,K,ile):
    X=[]; rng=np.random.default_rng(1)
    for _ in range(ile):
        p=rng.uniform(.15,.85); a=np.triu(rng.random((n,n))<p,1); g=rng.integers(0,3,n); a=np.triu(a^(np.add.outer(g,g)%3==0),1) if rng.random()<.5 else a; a=a|a.T; L=[];ds=[]
        for v in range(n):
            N=[i for i in range(n) if a[v][i]]; M=[i for i in range(n) if i!=v and not a[v][i]]; ds.append(len(N)); L+= [enc(len(W),a[np.ix_(W,W)]) for W in (N,M)]
        C=np.array(cechy_g6(L)); s=0
        for v in range(n): s=s+np.concatenate([[float(ds[v])**i for i in range(K+1)],rozw(ds[v],C[2*v:2*v+1],K,n,0)[0],rozw(ds[v],C[2*v+1:2*v+2],K,n,1)[0]])
        X.append(s)
    X=np.array(X); sk=np.abs(X).max(0)+1e-9; u,w,vt=np.linalg.svd(X/sk); rz=int((w/w[0]>1e-11).sum()); return (vt[rz:]/sk),w/w[0],rz
def wczytaj(p): return np.fromfile(p,dtype=np.int32).reshape(-1,15)
def sprawdz(n,K,log=True,stopnie=None):
    N,w,rz=tozsamosci(n,K,90 if K==4 else 50); q=K+1; ld=(K-1)+2*(K-2)+(11 if K>=4 else 0); wyk=[]
    DD=[d for d in range(n-18,14) if stopnie is None or d in stopnie]; AA={};BB={}
    for d in DD:
        AA[d]=rozw(d,wczytaj(f'/tmp/c35_{d}.bin'),K,n,0)@N[:,q:q+ld].T+np.array([float(d)**i for i in range(q)])@N[:,:q].T; BB[d]=rozw(d,wczytaj(f'/tmp/c44_{n-1-d}.bin'),K,n,1)@N[:,q+ld:].T
    k=len(N); S=max(max(np.abs(AA[d]).max(0).max(),np.abs(BB[d]).max()) for d in DD); sc=np.maximum(1e-9,np.max([np.abs(AA[d]).max(0) for d in DD]+[np.abs(BB[d]).max(0) for d in DD],0))
    for d in DD: AA[d]=AA[d]/sc; BB[d]=BB[d]/sc
    # dual: szukamy y: dla kazdego d: max_A y.a + max_B y.b <= -eps ; generowanie wierszy
    rows=[(d,0,0) for d in DD]; IA={d:{0} for d in DD}; IB={d:{0} for d in DD}; nd=len(DD)
    for it in range(400):
        # zmienne: y(k), za_d, zb_d, t ; min t ; y.a<=za_d ; y.b<=zb_d ; za_d+zb_d<=t ; |y|<=1
        M=[];b=[]
        for i,d in enumerate(DD):
            for j in IA[d]: r=np.zeros(k+2*nd+1); r[:k]=AA[d][j]; r[k+i]=-1; M.append(r);b.append(0)
            for j in IB[d]: r=np.zeros(k+2*nd+1); r[:k]=BB[d][j]; r[k+nd+i]=-1; M.append(r);b.append(0)
            r=np.zeros(k+2*nd+1); r[k+i]=r[k+nd+i]=1; r[-1]=-1; M.append(r);b.append(0)
        s=linprog(np.eye(1,k+2*nd+1,k+2*nd)[0],A_ub=np.array(M),b_ub=b,bounds=[(-1,1)]*k+[(None,None)]*(2*nd+1),method='highs'); y=s.x[:k]; t=s.x[-1]; n0=0; wart=-1e9
        for i,d in enumerate(DD):
            pa=AA[d]@y; pb=BB[d]@y; ja=int(pa.argmax()); jb=int(pb.argmax()); wart=max(wart,pa[ja]+pb[jb])
            if ja not in IA[d] and pa[ja]>s.x[k+i]+1e-10: IA[d].add(ja); n0+=1
            if jb not in IB[d] and pb[jb]>s.x[k+nd+i]+1e-10: IB[d].add(jb); n0+=1
        if t>-1e-8 or n0==0: break
    print(f'(4,5) n={n} K={K} stopnie {DD}: tozsamosci {k}, krokow {it+1}, wartosc {wart:.3g}:','WYKLUCZONE LICZENIEM' if wart<-1e-7 else 'liczenie przepuszcza',flush=True); return wart
if __name__=='__main__':
    for K in (2,3,4):
        for n in (28,27,26,25,24): sprawdz(n,K)
