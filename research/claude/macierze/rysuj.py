#!/usr/bin/env python3
"""Claude, 1.01.2027: macierze sąsiedztwa grafów brzegowych (prawdziwe grafy z repo; każdy sprawdzony: brak zakazanych klik)."""
import re, gzip, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Rectangle, Patch
from mac import *
CM=ListedColormap(['#2a6fbb','#d1495b','#e9e9e9'])
ex=[int(x) for x in re.findall(r'^\s+(\d{9,}),?\]?',open('../../../lean/RamseyCore/Exoo42.lean').read(),re.M)]
assert len(ex)==42
E=np.array([[(ex[i]>>j)&1 for j in range(42)] for i in range(42)]); assert (E==E.T).all() and dobra(E,5,5)
def cyk(n,S): return np.array([[int((i-j)%n in S) for j in range(n)] for i in range(n)])
C5=cyk(5,{1,4}); P17=cyk(17,{x*x%17 for x in range(1,17)}); C13=cyk(13,{1,5,8,12})
G24=g6(gzip.open(D+'r45_24.g6.gz','rt').readline())
# (4,5,24) cykliczny, jeśli jest: szukamy
best=None
for m in range(1<<12):
    S={d for k in range(12) if m>>k&1 for d in (k+1,24-k-1)}; M=cyk(24,S)
    if 9<=len(S)<=12 and dobra(M,4,5): best=sorted(d for d in S if d<=12); G24=M; break
C8=cyk(8,{1,4,7})
for M,s,t in ((C5,3,3),(P17,4,4),(C13,3,5),(C8,3,4),(G24,4,5),(1-G24-np.eye(24,dtype=int),5,4)): assert dobra(M,s,t),(s,t)
def rys(ax,M,tyt,siatka=True,fs=13):
    n=len(M); X=M.copy(); np.fill_diagonal(X,2); ax.imshow(X,cmap=CM,vmin=0,vmax=2,interpolation='nearest')
    ax.set_xticks([]);ax.set_yticks([]); [s.set_visible(False) for s in ax.spines.values()]
    if siatka:
        for k in range(n+1): ax.axhline(k-.5,color='white',lw=1.2 if n<20 else .5); ax.axvline(k-.5,color='white',lw=1.2 if n<20 else .5)
    ax.set_title(tyt,fontsize=fs,color='#222')
LEG=[Patch(color='#d1495b',label='czerwona krawędź'),Patch(color='#2a6fbb',label='niebieska krawędź'),Patch(color='#e9e9e9',label='przekątna')]
# 1: przekątna
fig=plt.figure(figsize=(8,12.2),facecolor='white'); gs=fig.add_gridspec(2,2,height_ratios=[1,2.05],hspace=.12,wspace=.08,left=.03,right=.97,top=.93,bottom=.05)
rys(fig.add_subplot(gs[0,0]),C5,'R(3,3) = 6:  graf na 5'); rys(fig.add_subplot(gs[0,1]),P17,'R(4,4) = 18:  graf na 17')
rys(fig.add_subplot(gs[1,:]),E,'R(5,5) ≥ 43:  graf Exoo na 42')
fig.suptitle('Rodzina przekątna: (3,3), (4,4), (5,5)',fontsize=16); fig.legend(handles=LEG,loc='lower center',ncol=3,frameon=False,fontsize=11)
fig.savefig('1_przekatna_33_44_55.png',dpi=130); plt.close()
# 2: drzewo liczb, z których rozwija się (5,5)
fig=plt.figure(figsize=(8,11.6),facecolor='white'); gs=fig.add_gridspec(3,6,hspace=.16,wspace=.25,left=.03,right=.97,top=.92,bottom=.05,height_ratios=[1.45,1,1])
rys(fig.add_subplot(gs[0,0:3]),G24,'(4,5):  24 wierzchołki'); rys(fig.add_subplot(gs[0,3:6]),1-G24-np.eye(24,dtype=int),'(5,4):  ta sama, kolory zamienione')
rys(fig.add_subplot(gs[1,0:3]),C13,'(3,5):  13 wierzchołków'); rys(fig.add_subplot(gs[1,3:6]),P17,'(4,4):  17 wierzchołków')
rys(fig.add_subplot(gs[2,0:3]),C8,'(3,4):  8 wierzchołków'); rys(fig.add_subplot(gs[2,3:6]),C5,'(3,3):  5 wierzchołków')
fig.suptitle('Mniejsze liczby, z których rozwija się (5,5)',fontsize=16); fig.legend(handles=LEG,loc='lower center',ncol=3,frameon=False,fontsize=11)
fig.savefig('2_rodzice_45_44_35.png',dpi=130); plt.close()
# 3: (5,5) rozłożone na bloki
deg=E.sum(1); v=int(np.argmax(deg)); A=[x for x in range(42) if E[v,x]]; B=[x for x in range(42) if x!=v and not E[v,x]]
def por(V,c):  # wewnątrz: wierzchołek o największym stopniu, potem jego czerwoni, potem niebiescy
    w=max(V,key=lambda x:sum(E[x,y] for y in V)); r=[x for x in V if E[w,x]]; b=[x for x in V if x!=w and not E[w,x]]; return [w]+r+b,len(r),len(b)
Ao,ar,ab=por(A,0); Bo,br,bb=por(B,0); o=[v]+Ao+Bo; M=E[np.ix_(o,o)]
sub=lambda V:E[np.ix_(V,V)]
assert dobra(sub(A),4,5) and dobra(sub(B),5,4) and dobra(sub(Ao[1:1+ar]),3,5) and dobra(sub(Ao[1+ar:]),4,4) and dobra(sub(Bo[1:1+br]),4,4) and dobra(sub(Bo[1+br:]),5,3)
fig,ax=plt.subplots(figsize=(8,9.2),facecolor='white'); fig.subplots_adjust(left=.03,right=.97,top=.9,bottom=.09); rys(ax,M,'')
def ram(p,k,tx,lw=3.2,col='#111',fs=15): 
    ax.add_patch(Rectangle((p-.5,p-.5),k,k,fill=False,ec=col,lw=lw)); ax.text(p+k/2-.5,p+k/2-.5,tx,ha='center',va='center',fontsize=fs,color='#111',bbox=dict(boxstyle='round,pad=.3',fc='white',ec=col,alpha=.93))
a,b=len(A),len(B)
ram(2,ar,f'(3,5)\n{ar}',2,fs=11); ram(2+ar,ab,f'(4,4)\n{ab}',2,fs=11); ram(1+a+1,br,f'(4,4)\n{br}',2,fs=11); ram(2+a+br,bb,f'(5,3)\n{bb}',2,fs=11)
ax.add_patch(Rectangle((.5,.5),a,a,fill=False,ec='#111',lw=4)); ax.add_patch(Rectangle((a+.5,a+.5),b,b,fill=False,ec='#111',lw=4))
ax.text(a/2+.5,-1.1,f'A = graf (4,5), {a} wierzchołków',ha='center',fontsize=12.5); ax.text(a+b/2+.5,-1.1,f'B = graf (5,4), {b} wierzchołków',ha='center',fontsize=12.5)
fig.suptitle('Ten sam graf (5,5) na 42, wierzchołki przestawione',fontsize=16); fig.legend(handles=LEG,loc='lower center',ncol=3,frameon=False,fontsize=11)
fig.savefig('3_55_z_blokow.png',dpi=130); plt.close()
# pomiary
AB=E[np.ix_(A,B)]
print('krążący (4,5,24):',best,'| v',v,'deg',a,b,'| bloki',ar,ab,br,bb,'| A-B czerwonych',AB.sum(),'z',a*b)
print('zgodność z macierzą krążącą, mod 42 / mod 43 / same przekątne:',cyrk(E))
n=42; d={}
for i in range(n):
    for j in range(i): k=i-j; k=min(k,43-k); d.setdefault(k,[0,0])[E[i,j]]+=1
zl=sum(min(x) for x in d.values()); print('mod 43: wyjątków',zl,'z 861; czerwone różnice',[k for k in sorted(d) if d[k][1]>d[k][0]])
S={k for k in d if d[k][1]>d[k][0]}; S|={43-k for k in S}; Z=cyk(43,S); J=lambda M,c:[ [x for x in range(len(M)) if x!=i and M[i,x]==c] for i in range(len(M))]
def ile(M,c,k):
    A=[sum(1<<j for j in range(len(M)) if j!=i and M[i,j]==c) for i in range(len(M))]
    def e(X,k):
        if k==1: return bin(X).count('1')
        r=0
        while X: i=(X&-X).bit_length()-1; X&=X-1; r+=e(X&A[i],k-1)
        return r
    return e((1<<len(M))-1,k)
print('pełna macierz krążąca K43: czerwonych K5',ile(Z,1,5),'niebieskich K5',ile(Z,0,5))
for u in range(43):
    pass
V=list(range(42)); print('ta sama bez ostatniego wierzchołka (K42): K5 =',ile(Z[np.ix_(V,V)],1,5)+ile(Z[np.ix_(V,V)],0,5),'; E różni się od niej na',int((Z[np.ix_(V,V)]!=E).sum()//2),'krawędziach')
# 4: wzór + wyjątki
W=Z[np.ix_(V,V)]; X=W.copy(); np.fill_diagonal(X,2)
fig,ax=plt.subplots(figsize=(8,9.2),facecolor='white'); fig.subplots_adjust(left=.03,right=.97,top=.9,bottom=.09); rys(ax,E,'kolor zależy tylko od różnicy i − j (mod 43);  czarne = 16 krawędzi wbrew regule',fs=12)
wy=[(i,j) for i in range(42) for j in range(42) if i!=j and W[i,j]!=E[i,j]]
for i,j in wy: ax.add_patch(Rectangle((j-.5,i-.5),1,1,fc='#111',ec='white',lw=.8))
fig.suptitle('Graf Exoo na 42: prosty wzór plus 16 poprawek',fontsize=16); fig.legend(handles=LEG+[Patch(color='#111',label='wyjątek')],loc='lower center',ncol=4,frameon=False,fontsize=11)
fig.savefig('4_wzor_i_wyjatki.png',dpi=130)
print('wyjątki:',[(j,i,'na czerwoną' if E[i,j] else 'na niebieską') for i,j in wy if j<i])
