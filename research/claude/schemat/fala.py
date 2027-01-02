"""Claude, 2.01.2027 (pytanie M. Machury o 'fale' i miejsca kary). Udzial kary = kara/(lewe+gorne). Czy fala jest w samej tabeli, czy w modelu? Porownanie: znane pola, przedzialy z literatury, tabela bez kar (Pascal)."""
import csv,numpy as np; from math import comb,log
T=np.array([[int(x) for x in r[1:]] for r in list(csv.reader(open('tabela50.csv')))[1:]],dtype=object); N=50
t=lambda i,j:T[i-1,j-1]; c=lambda i,j:t(i-1,j)+t(i,j-1)-t(i,j); u=lambda i,j:float(c(i,j)/(t(i-1,j)+t(i,j-1)))
print('UDZIAL KARY % (model; znane pola prawdziwe)')
K=[3,4,5,6,8,10,15,20,30,40,50]; print('s\\t',*[f'{k:5}' for k in K])
for i in K: print(f'{i:3}',*[f'{100*u(i,j):5.1f}' for j in K])
print('ZNANE:',{(s,k):round(100*u(s,k),1) for s,k in [(3,j) for j in range(3,10)]+[(4,4),(4,5),(5,5)]})
G={tuple(map(int,l.split()[:2])):tuple(map(int,l.split()[2:4])) for l in open('granice.txt')}
ex={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25}
def g(s,k):
    if s>k:s,k=k,s
    return (k,k) if s==2 else (ex[s,k],)*2 if (s,k) in ex else G.get((s,k))
print('PRZEDZIALY kary z samych granic literatury (bez modelu):')
for s,k in [(3,10),(3,11),(3,12),(3,13),(3,14),(3,15),(4,6),(4,7),(4,8),(5,5),(5,6),(5,7),(6,6),(7,7),(8,8)]:
    a,b,d=g(s-1,k),g(s,k-1),g(s,k)
    if a and b and d: lo,hi=a[0]+b[0]-d[1],a[1]+b[1]-d[0]; print((s,k),'R',d,'kara',max(0,lo),'-',hi,'model',c(s,k))
# parzystosc w modelu i gladkosc
pr=[(i,j) for i in range(3,51) for j in range(i,51)]
for n,f in (('obie parzyste',lambda a,b:a%2==0==b%2),('obie nieparzyste',lambda a,b:a%2==1==b%2),('mieszane',lambda a,b:a%2!=b%2)):
    v=[u(i,j) for i,j in pr if i>=8 and f(t(i-1,j),t(i,j-1))]; print('model, sredni udzial,',n,round(100*np.mean(v),2),len(v))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
U=np.array([[100*u(i,j) for j in range(3,51)] for i in range(3,51)]); LR=np.array([[log(t(i,j))/log(10) for j in range(1,51)] for i in range(1,51)]); P=np.array([[log(comb(i+j-2,i-1))/log(10) for j in range(1,51)] for i in range(1,51)])
plt.rcParams.update({'font.size':15}); f,ax=plt.subplots(1,3,figsize=(24,8.6)); X=range(1,51)
for a,M,ti in ((ax[0],P,'Fala BEZ kar (czysty Pascal)'),(ax[1],LR,'Fala Z karami (nasza tabela)')):
    cs=a.contour(X,X,M,levels=range(1,int(M.max())+1,2),colors='#2a78d6',linewidths=2); a.clabel(cs,fmt=lambda v:f'$10^{{{int(v)}}}$',fontsize=13); a.set_title(ti+'\nlinie łączą pola o równej liczbie')
im=ax[2].imshow(U,cmap='Blues',extent=(2.5,50.5,50.5,2.5)); ax[2].set_title('Jaką część sumy (lewe + górne) zabiera kara, w %'); plt.colorbar(im,ax=ax[2],fraction=.046)
ax[2].add_patch(plt.Rectangle((2.5,2.5),7,1,fill=False,ec='#e34948',lw=2.5)); ax[2].add_patch(plt.Rectangle((2.5,3.5),3,1,fill=False,ec='#e34948',lw=2.5)); ax[2].text(12,6.3,'czerwona ramka: znane pola,\nreszta to model',color='#222',fontsize=14,bbox=dict(fc='white',ec='none',alpha=.85),va='top')
for a in ax: a.set_xlim(1 if a is not ax[2] else 2.5,50.5); a.set_ylim(50.5,1 if a is not ax[2] else 2.5); a.set_aspect('equal'); a.set_xlabel('t'); a.set_ylabel('s')
plt.tight_layout(); plt.savefig('fala.png',dpi=85)
