#!/usr/bin/env python3
"""Claude, 1.01.2027: niepewnosc schematu dla (5,5), porownanie na polach nieznanych, wariant z zalozonym 43 i plansza 10x10."""
import io,contextlib,numpy as np
from math import log
with contextlib.redirect_stdout(io.StringIO()): from porownanie import M,K,G,R,L,n_z,lam
un=[k for k in sorted(G) if k not in R]; waskie=[k for k in un if G[k][1]/G[k][0]<1.35]
for n,f in list(M.items())[:5]:
    v={k:f(K,k) for k in un}; z=lambda S:sum(G[k][0]-.5<=v[k]<=G[k][1]+.5 for k in S); j=sorted(f([q for q in K if q!=k],(5,5)) for k in K)
    print(f'{n}: w granicach {z(un)} z {len(un)}, w waskich (gora/dol<1,35) {z(waskie)} z {len(waskie)}; (5,5) = {v[5,5]:.1f}, po ukryciu po jednym polu od {j[0]:.1f} do {j[-1]:.1f}')
obc2=M['obciazenie rosnace, 2 liczby']
# zalozenie 43 jako dziesiate pole
R[5,5]=43; lam[5,5]=L(5,5,42)[0]; K2=K+[(5,5)]; v={k:obc2(K2,k) for k in un}; print('z zalozonym R(5,5)=43: w granicach',sum(G[k][0]-.5<=v[k]<=G[k][1]+.5 for k in un),'z',len(un),[(k,round(v[k],1),G[k]) for k in un if not G[k][0]-.5<=v[k]<=G[k][1]+.5][:5],'sam schemat w (5,5):',round(v[5,5],1))
T={}
for s in range(1,11):
    for t in range(s,11): T[s,t]=T[t,s]=1 if s==1 else t if s==2 else obc2(K,(s,t))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
del R[5,5]; fig,ax=plt.subplots(figsize=(11,12)); ax.set_xlim(0,10); ax.set_ylim(10,-.1); ax.axis('off')
for i in range(1,11):
    for j in range(1,11):
        k=(min(i,j),max(i,j)); x=T[i,j]; r=round(x)
        if min(i,j)<3: c='#dfe7f1'; d=''
        elif k in R: c='#bfe3c0' if r==R[k] else '#f3d27a'; d=f'prawda {R[k]}'
        else: ok=G[k][0]-.5<=x<=G[k][1]+.5; c='#ffffff' if ok else '#f2b8b5'; d=f'{G[k][0]}–{G[k][1]}'
        ax.add_patch(plt.Rectangle((j-1,i-1),1,1,fc=c,ec='#333',lw=1)); ax.text(j-.5,i-.55,str(r),ha='center',va='center',fontsize=15 if r<1000 else 13,weight='bold' if i==j else 'normal')
        if d: ax.text(j-.5,i-.17,d,ha='center',va='center',fontsize=8.5,color='#444')
for q in range(10): ax.text(q+.5,-.05,str(q+1),ha='center',va='bottom',fontsize=11); ax.text(-.12,q+.5,str(q+1),ha='right',va='center',fontsize=11)
ax.set_title('Schemat obciążenia: wartość z wzoru, pod nią prawda albo znane granice\nzielone: trafione, żółte: nietrafione, białe: w granicach, czerwone: poza',fontsize=12.5,pad=24)
plt.savefig('plansza_schemat.png',dpi=130,bbox_inches='tight')
print('czesc czerwona ze schematu vs prawdziwe grafy krytyczne:',{k:(round(L(*k,n)[1],3),round(d,3)) for k,n,d in (((3,5),13,4/12),((3,6),17,(5-.176)/16),((3,7),22,(6-.228)/21),((3,8),27,(7-.313)/26),((3,9),35,8/34),((4,4),17,.5),((4,5),24,(13-2.767)/23),((5,5),42,.5))})
