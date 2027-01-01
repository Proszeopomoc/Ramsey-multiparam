#!/usr/bin/env python3
"""Claude, 1.01.2027: plansza do (20,20) z kara liczona na kazdym polu:
kara = [p/2] - [a/[q/d]],  p<=q: lewe i gorne pole, d: pole po skosie, a: mniejszy numer.  Znane R(s,t) wpisane prawdziwe."""
import csv, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.patches as mp
G={}
for l in open('granice.txt'): a,b,x,y=map(int,l.split()); G[a,b]=(x,y if y<9e14 else None)
Z={k:v[0] for k,v in G.items() if v[0]==v[1]}
def kara(p,q,d,a): return p//2-a//(q//d)
R={};P={};W={}
for t in range(1,21): R[1,t]=1
g=lambda i,j:R[min(i,j),max(i,j)]
for s in range(2,21):
    for t in range(s,21):
        if s==2: R[s,t]=t; continue
        u,l,d=g(s-1,t),g(s,t-1),g(s-1,t-1); W[s,t]=kara(min(u,l),max(u,l),d,s)
        R[s,t]=Z.get((s,t),u+l-W[s,t]); P[s,t]=u+l-R[s,t]
def ok(k): x,y=G[k]; return x<=R[k] and (y is None or R[k]<=y)
assert all(ok(k) for k in G),[k for k in G if not ok(k)]
print('pol z porownaniem:',len(G),'wszystkie zgodne; nieznanych wsrod nich',len(G)-len(Z))
print('znane pola, kara z reguly / prawdziwa:',{k:(W[k],P[k]) for k in sorted(Z)})
print('przekatna:',[(s,R[s,s],P.get((s,s))) for s in range(3,21)]); print('wiersz 3:',[R[3,t] for t in range(3,21)]); print('wiersz 4:',[R[4,t] for t in range(4,21)])
w=csv.writer(open('plansza_regula.csv','w')); w.writerow(['s\\t']+list(range(2,21))); [w.writerow([s]+[g(s,t) for t in range(2,21)]) for s in range(2,21)]
C={'z':'#dfe7f1','ok':'#d8efd3','?':'#f3f3f3'}; st=lambda k:'z' if k[0]==2 or k in Z else 'ok' if k in G else '?'
def rys(N,plik,w,fs,kr):
    fig,ax=plt.subplots(figsize=(w,w*1.1),facecolor='white'); fig.subplots_adjust(left=.05,right=.985,top=.885,bottom=.065); ax.set_xlim(1.5,N+.5); ax.set_ylim(N+.5,1.5); ax.set_aspect('equal')
    for s in range(2,N+1):
        for t in range(2,N+1):
            k=(min(s,t),max(s,t)); v=f'{R[k]:,}'.replace(',',' '); ax.add_patch(plt.Rectangle((t-.5,s-.5),1,1,fc=C[st(k)],ec='white',lw=1.5))
            b=kr and k[0]>2; ax.text(t,s-.08 if b else s,v,ha='center',va='center',fontsize=fs if len(v)<7 else fs*6.6/len(v),fontweight='bold' if s==t else 'normal',color='#222')
            if b: ax.text(t,s+.3,f'−{P[k]}' if P[k] else '0',ha='center',va='center',fontsize=fs*.62,color='#8a4b00')
    ax.add_patch(plt.Rectangle((4.5,4.5),1,1,fill=False,ec='#111',lw=3)); ax.set_xticks(range(2,N+1)); ax.set_yticks(range(2,N+1)); ax.xaxis.tick_top(); ax.tick_params(length=0,labelsize=fs*.9 if kr else 16); [x.set_visible(False) for x in ax.spines.values()]
    fig.text(.05,.965,'Hipotetyczna plansza: kara liczona na każdym polu',fontsize=fs*1.3 if kr else 24); fig.text(.05,.94,'małe liczby: kara na danym polu' if kr else 'do (20,20)',fontsize=fs*.95 if kr else 17,color='#444')
    fig.legend(handles=[mp.Patch(color=C[a],label=b) for a,b in (('z','znane dokładnie'),('ok','mieści się w granicach'),('?','brak pełnego porównania'))][:2 if N<=10 else 3],loc='lower center',ncol=3,frameon=False,fontsize=fs*.85 if kr else 16); fig.savefig(plik,dpi=130)
rys(10,'10_plansza_regula_do10.png',8.4,13,True); rys(20,'11_plansza_regula_do20.png',22,16,False)
