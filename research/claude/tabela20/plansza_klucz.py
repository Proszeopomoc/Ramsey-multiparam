#!/usr/bin/env python3
"""Claude, 1.01.2027 (klucz: M. Machury plansza 'lewe + gorne - kara'): 1..20 x 1..20, brzeg z jedynek.
Kara: znana prawdziwa; (5,5): hipotetyczne 7; gdzie indziej NAJMNIEJSZA kara, o ktorej wiadomo, ze musi byc:
1, gdy oba sasiednie pola sa parzyste (Greenwood-Gleason), i tyle, by nie przekroczyc znanej gornej granicy (granice.txt).
Zatem: kazda liczba to gorna granica R(s,t), pod warunkiem R(5,5) <= 43."""
import csv, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.patches as mp
G={}
for l in open('granice.txt'): a,b,x,y=map(int,l.split()); G[a,b]=(x,y if y<9e14 else None)
Z={k for k,v in G.items() if v[0]==v[1]}; N=20; R={};P={};T={}
g=lambda i,j:R[min(i,j),max(i,j)]
for s in range(1,N+1):
    for t in range(s,N+1):
        k=(s,t)
        if s==1: R[k]=1;P[k]=0;T[k]='b';continue
        u,l=g(s-1,t),g(s,t-1); sm=u+l; x=sm-(1 if u%2==0 and l%2==0 else 0); T[k]='p' if x<sm else '0'
        if k in Z: x=G[k][0]; T[k]='z' if sm-x else '0'
        elif k==(5,5): x=43; T[k]='h'
        elif k in G and G[k][1] is not None and G[k][1]<x: x=G[k][1]; T[k]='w'
        R[k]=x;P[k]=sm-x
zle=[k for k in G if R[k]<G[k][0] or (G[k][1] is not None and R[k]>G[k][1])]; assert not zle,zle
assert all(R[k]==g(k[0]-1,k[1])+g(k[0],k[1]-1)-P[k] for k in R if k[0]>1)
print('sprzecznych pol:',len(zle),'z',len(G)); print('przekatna:',[(s,R[s,s],P[s,s]) for s in range(1,N+1)])
for s in range(3,8): print('wiersz',s,[(t,R[s,t],P[s,t]) for t in range(s,16)])
w=csv.writer(open('plansza_klucz.csv','w')); w.writerow(['s\\t']+list(range(1,N+1))); [w.writerow([s]+[g(s,t) for t in range(1,N+1)]) for s in range(1,N+1)]
C={'b':'#dfe7f1','0':'#ffffff','z':'#f3d27a','w':'#f3d27a','p':'#fbf0cf','h':'#f6d9dd'}
def rys(n,plik,wd,fs):
    fig,ax=plt.subplots(figsize=(wd,wd*1.13),facecolor='white'); fig.subplots_adjust(left=.05,right=.985,top=.885,bottom=.085); ax.set_xlim(.5,n+.5); ax.set_ylim(n+.5,.5); ax.set_aspect('equal')
    for s in range(1,n+1):
        for t in range(1,n+1):
            k=(min(s,t),max(s,t)); v=f'{R[k]:,}'.replace(',',' '); ax.add_patch(plt.Rectangle((t-.5,s-.5),1,1,fc=C[T[k]],ec='#555',lw=.9))
            f=fs*(1 if len(v)<6 else 5.4/len(v)); ax.text(t,s-.1 if P[k] else s,v,ha='center',va='center',fontsize=f,fontweight='bold' if s==t else 'normal',color='#111')
            if P[k]: q=f'−{P[k]:,}'.replace(',',' '); ax.text(t,s+.3,q,ha='center',va='center',fontsize=fs*.64*(1 if len(q)<8 else 7/len(q)),color='#8a4b00')
    ax.add_patch(plt.Rectangle((4.5,4.5),1,1,fill=False,ec='#111',lw=3.2)); ax.set_xticks(range(1,n+1)); ax.set_yticks(range(1,n+1)); ax.xaxis.tick_top(); ax.tick_params(length=0,labelsize=fs*.95); [x.set_visible(False) for x in ax.spines.values()]
    m=1 if n<=10 else 1.35
    fig.text(.05,.965,'Pole = pole z lewej + pole z góry − kara',fontsize=fs*1.35*m); fig.text(.05,.938,f'od (1,1) do ({n},{n}), przy założeniu R(5,5) = 43',fontsize=fs*.95*m,color='#444')
    H=[('b','brzeg: same jedynki'),('0','kara 0'),('p','kara 1 za parzystość'),('z','kara znana lub wymuszona granicą'),('h','(5,5): hipotetyczne −7')]
    fig.legend(handles=[mp.Patch(fc=C[a],ec='#555',label=b) for a,b in H],loc='lower center',ncol=3 if n<=10 else 5,frameon=False,fontsize=fs*.82*m); fig.savefig(plik,dpi=130)
rys(10,'12_plansza_klucz_do10.png',8.6,12.5); rys(20,'13_plansza_klucz_do20.png',23,15.5)
