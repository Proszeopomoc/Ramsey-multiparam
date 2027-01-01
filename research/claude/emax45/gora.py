#!/usr/bin/env python3
"""Claude, 1.01.2027: gorna granica liczby krawedzi grafu (4,5) na m z samego liczenia (tozsamosci do K wierzcholkow, pelne listy (3,5),(4,4)). Kontrola: m=24, prawda 132."""
import sys,os; sys.path.insert(0,'../kappa')
from lp import *
from scipy.optimize import linprog
def maks(n,K):
    N,w,rz=tozsamosci(n,K,90 if K==4 else 50); q=K+1; ld=(K-1)+2*(K-2)+(11 if K>=4 else 0); DD=[d for d in range(max(6,n-18),14)]; AA={};BB={}
    for d in DD: AA[d]=rozw(d,wczytaj(f'/tmp/c35_{d}.bin'),K,n,0)@N[:,q:q+ld].T+np.array([float(d)**i for i in range(q)])@N[:,:q].T; BB[d]=rozw(d,wczytaj(f'/tmp/c44_{n-1-d}.bin'),K,n,1)@N[:,q+ld:].T
    k=len(N); sc=np.maximum(1e-9,np.max([np.abs(AA[d]).max(0) for d in DD]+[np.abs(BB[d]).max(0) for d in DD],0))
    for d in DD: AA[d]/=sc; BB[d]/=sc
    IA={d:{0} for d in DD}; IB={d:{0} for d in DD}; nd=len(DD)
    for it in range(600): # dual: min t: d + max y.a + max y.b <= t
        M=[];b=[]
        for i,d in enumerate(DD):
            for j in IA[d]: r=np.zeros(k+2*nd+1); r[:k]=AA[d][j]; r[k+i]=-1; M.append(r);b.append(0)
            for j in IB[d]: r=np.zeros(k+2*nd+1); r[:k]=BB[d][j]; r[k+nd+i]=-1; M.append(r);b.append(0)
            r=np.zeros(k+2*nd+1); r[k+i]=r[k+nd+i]=1; r[-1]=-1; M.append(r);b.append(-d)
        s=linprog(np.eye(1,k+2*nd+1,k+2*nd)[0],A_ub=np.array(M),b_ub=b,bounds=[(-1e4,1e4)]*k+[(None,None)]*(2*nd+1),method='highs'); y=s.x[:k]; n0=0; g=-1e9
        for i,d in enumerate(DD):
            pa=AA[d]@y; pb=BB[d]@y; ja=int(pa.argmax()); jb=int(pb.argmax()); g=max(g,d+pa[ja]+pb[jb])
            if ja not in IA[d] and pa[ja]>s.x[k+i]+1e-7: IA[d].add(ja); n0+=1
            if jb not in IB[d] and pb[jb]>s.x[k+nd+i]+1e-7: IB[d].add(jb); n0+=1
        if n0==0 or g-s.x[-1]<1e-4: break
    print(f'm={n} K={K}: sredni stopien <= {g:.4f}, krawedzi <= {int(n*g/2+1e-6)} (krokow {it+1})',flush=True)
for n in (24,23,22,21):
    for K in (2,4): maks(n,K)
