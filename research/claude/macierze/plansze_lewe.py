#!/usr/bin/env python3
"""Claude, 1.01.2027: lewe plansze s x t. Pole (i,j) = pole po lewej + pole nad - ladunek c(i,j); ostatnie pole = R(s,t).
Rownowaznie: liczba drog od rogu do rogu minus ladunki wazone liczba drog (tozsamosc ladunkow, Lean: charge_identity)."""
from math import comb
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(4,4):18,(4,5):25}
def r(i,j):
    i,j=min(i,j),max(i,j); return 1 if i==1 else j if i==2 else R.get((i,j))
def c(i,j): return 0 if min(i,j)<3 else r(i-1,j)+r(i,j-1)-r(i,j)
fig=plt.figure(figsize=(8,15.5),facecolor='white')
def pl(s,t,x,y,w=.088):
    dr=comb(s+t-2,s-1); od=[(c(i,j)*comb(s-i+t-j,s-i)) for i in range(3,s+1) for j in range(3,t+1) if (i,j)!=(5,5) and c(i,j)]
    h=w*8/15.5; ax=fig.add_axes([x,y-h*s,w*t,h*s]); ax.set_xlim(0,t); ax.set_ylim(s,0); ax.axis('off')
    for i in range(1,s+1):
        for j in range(1,t+1):
            u=(i,j)==(5,5); k=None if u else c(i,j); f='#f6d9dd' if u else '#f3d27a' if k else '#dfe7f1' if min(i,j)==1 else '#ffffff'
            ax.add_patch(plt.Rectangle((j-1,i-1),1,1,fc=f,ec='#333',lw=3 if (i,j)==(s,t) else 1.1,zorder=3 if (i,j)==(s,t) else 2))
            ax.text(j-.5,i-.55 if k else i-.5,'?' if u else r(i,j),ha='center',va='center',fontsize=17,fontweight='bold' if (i,j)==(s,t) else 'normal',zorder=4)
            if k: ax.text(j-.5,i-.18,f'−{k}',ha='center',va='center',fontsize=11,color='#8a4b00',zorder=4)
    if (s,t)==(5,5): z=f'{dr} dróg − {sum(od)} = 50 − ?'
    else: z=f'{dr} dróg'+(f' − {sum(od)}' if od else '')+f' = {r(s,t)}'
    fig.text(x,y+.008,f'({s},{t}):  {z}',fontsize=14,color='#222')
pl(3,3,.05,.91); pl(4,4,.53,.91); pl(4,5,.05,.66); pl(3,7,.05,.43,.088); pl(5,5,.05,.235,.088)
fig.text(.05,.965,'Lewe plansze: pole = pole z lewej + pole z góry − kara',fontsize=17)
for k,(f,l) in enumerate([('#dfe7f1','brzeg: same jedynki'),('#ffffff','kara 0'),('#f3d27a','kara (ładunek)'),('#f6d9dd','nieznane')]):
    fig.patches.append(plt.Rectangle((.56,.20-k*.028),.03,.0155,transform=fig.transFigure,fc=f,ec='#333')); fig.text(.61,.203-k*.028,l,fontsize=13)
fig.savefig('6_plansze_lewe.png',dpi=130)
