#!/usr/bin/env python3
"""Claude, 1.01.2027: tabela do (50,50) ze schematu obciazenia. Znane pola wpisane dokladnie, (5,5)=43 ZALOZONE, reszta ze wzoru L(s,t,R-1)=a+b ln R
(a,b dopasowane do 9 znanych pol i 43), przycieta do znanych granic i do sumy sasiadow minus parzystosc. Kara = lewy + gorny - pole."""
import csv,numpy as np
from math import log,exp,comb
R={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25,(5,5):43}; G={}
for l in open('granice.txt'): a,b,x,y=map(int,l.split()); G[a,b]=(x,y)
def L(s,t,n):
    lo,hi=0.,1.
    for _ in range(60):
        p=(lo+hi)/2
        if log(n-s+2)+(s-2)*log(p)-log(t-1)<log(n-t+2)+(t-2)*log(1-p)-log(s-1): lo=p
        else: hi=p
    return (n-s+2)*p**(s-2)/(t-1)
B,A=np.polyfit([log(v) for v in R.values()],[L(*k,v-1) for k,v in R.items()],1); print(f'obciazenie = {A:.4f} + {B:.4f} ln R')
def wz(s,t):
    lo,hi=log(s+t),log(float(comb(s+t-2,s-1)))*1.0001+.1
    for _ in range(70):
        m=(lo+hi)/2; n=exp(m)
        if L(s,t,n-1)<A+B*m: lo=m
        else: hi=m
    return exp(lo)
N=50; T={}; typ={}; przy=[]; 
for s in range(1,N+1):
    for t in range(s,N+1):
        if s==1: v=1;q='b'
        elif s==2: v=t;q='b'
        elif (s,t) in R: v=R[s,t]; q='z' if (s,t)!=(5,5) else 'h'
        else:
            x=wz(s,t); v=round(x); q='w'; p,r=T[s-1,t],T[s,t-1]; g=p+r-(p%2==0 and r%2==0)
            lo=max(G.get((s,t),(0,0))[0],r+2*s-3,p+2*t-3); hi=min(G.get((s,t),(0,10**40))[1],g); w=min(max(v,lo),hi)
            if w!=v: przy.append(((s,t),v,w)); q='p'
            v=w; assert lo<=hi,(s,t,lo,hi)
        T[s,t]=T[t,s]=v; typ[s,t]=typ[t,s]=q
print('pol ze wzoru przycietych:',len(przy),przy[:15]); c=lambda i,j:T[i-1,j]+T[i,j-1]-T[i,j]
assert all(c(i,j)>=0 for i in range(2,N+1) for j in range(2,N+1)); print('kary >= 0 wszedzie; w granicach',sum(G[k][0]<=T[k]<=G[k][1] for k in G if k in T),'z',len([k for k in G if k in T]))
print('przekatna',{k:(T[k,k] if T[k,k]<10**6 else f'{T[k,k]:.3g}') for k in (3,4,5,6,7,8,9,10,15,20,30,40,50)})
print('kara / suma sasiadow na przekatnej',{k:round(c(k,k)/(T[k-1,k]+T[k,k-1]),3) for k in (5,6,8,10,20,30,40,50)})
with open('tabela50.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['s\\t']+list(range(1,N+1))); [w.writerow([i]+[T[i,j] for j in range(1,N+1)]) for i in range(1,N+1)]
with open('kary50.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['s\\t']+list(range(2,N+1))); [w.writerow([i]+[c(i,j) for j in range(2,N+1)]) for i in range(2,N+1)]
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def fm(v):
    if v<10**5: return str(v)
    for u,z in ((10**18,'E'),(10**15,'P'),(10**12,'T'),(10**9,'G'),(10**6,'M'),(10**3,'k')):
        if v>=u: y=v/u; return (f'{y:.0f}' if y>=100 else f'{y:.1f}')+z
kol={'b':'#dfe7f1','z':'#bfe3c0','h':'#f6c9d3','w':'#ffffff','p':'#f7e3ad'}
fig,ax=plt.subplots(figsize=(50,31)); ax.set_xlim(-1,N); ax.set_ylim(N,-1.2); ax.axis('off')
for i in range(1,N+1):
    ax.text(-.15,i-.5,str(i),ha='right',va='center',fontsize=17,weight='bold'); ax.text(i-.5,-.12,str(i),ha='center',va='bottom',fontsize=17,weight='bold')
    for j in range(1,N+1):
        ax.add_patch(plt.Rectangle((j-1,i-1),1,1,fc=kol[typ[i,j]],ec='#777',lw=.6)); ax.text(j-.5,i-.62,fm(T[i,j]),ha='center',va='center',fontsize=14,weight='bold' if i==j else 'normal')
        if i>2 and j>2: ax.text(j-.5,i-.2,'−'+fm(c(i,j)),ha='center',va='center',fontsize=9.5,color='#8a5a00')
ax.set_title('Pole = lewe + górne − kara, do (50,50), ze schematu obciążenia     zielone: znane dokładnie · różowe: założone 43 · białe: ze wzoru · żółte: ze wzoru, przycięte do znanych ograniczeń     k=10³ M=10⁶ G=10⁹ T=10¹² P=10¹⁵ E=10¹⁸',fontsize=24,pad=26)
plt.savefig('tabela50.png',dpi=110,bbox_inches='tight')
