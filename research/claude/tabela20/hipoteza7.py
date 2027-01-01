#!/usr/bin/env python3
"""Claude, 1.01.2027 (hipoteza M. Machury): znane R(s,t), a na kazdym nieznanym polu lewe + gorne - 7, w tym (5,5) = 50 - 7 = 43. Do 20x20.
Wariant 'dociety': ta sama regula, ale wartosc przesunieta do najblizszej dozwolonej przez znane granice (DS1.18, tab. Ia/Ib) - pokazuje, jaka kara jest wymuszona."""
import re, csv
src=open('porownanie.py').read(); K=eval(re.search(r'K=(\{.*?\})\n',src,re.S)[1])
K|={(3,11):(47,50),(3,12):(53,59),(3,13):(60,68),(3,14):(67,77),(3,15):(74,87),(3,16):(82,97),(3,17):(92,109),(3,18):(99,120),(3,19):(106,132),(3,20):(111,145)}
K|={(4,11):(102,170),(4,12):(128,210),(4,13):(138,256),(4,14):(147,307),(4,15):(158,364),(5,11):(183,511),(5,12):(203,672),(5,13):(233,860),(5,14):(267,1081),(5,15):(275,1341),
(6,11):(262,1346),(6,12):(294,1855),(6,13):(347,2499),(6,14):(401,3301),(6,15):(434,4305),(7,11):(405,3197),(7,12):(417,4665),(7,13):(511,6653)}  # odczyt z tab. Ia/Ib przez narzedzie, wyrownanie kolumn warte ponownego sprawdzenia
Z={k:v[0] for k,v in K.items() if v[0]==v[1]}
def plansza(dociety=False,N=20):
    R={};P={}
    for s in range(2,N+1):
        for t in range(s,N+1):
            if s==2: R[s,t]=t; continue
            g=R[s-1,t]; l=R[min(s,t-1),max(s,t-1)]
            x=Z.get((s,t),g+l-7)
            if dociety and (s,t) in K: x=min(max(x,K[s,t][0]),K[s,t][1])
            R[s,t]=x; P[s,t]=g+l-x
    return R,P
if __name__=='__main__':
    R,P=plansza(); D,Q=plansza(True)
    zle=[(k,R[k],K[k]) for k in sorted(K) if not K[k][0]<=R[k]<=K[k][1]]; ok=[k for k in K if k not in Z and K[k][0]<=R[k]<=K[k][1]]
    print('zgodne z granicami (nieznane pola):',len(ok),sorted(ok)); print('sprzeczne:',len(zle)); [print('  ',z) for z in zle]
    print('przekatna:',[(s,R[s,s]) for s in range(3,21)])
    print('pola, gdzie granice wymuszaja kare inna niz 7 (przy reszcie wedlug reguly):'); print('  ',{k:Q[k] for k in sorted(K) if k not in Z and Q[k]!=7})
    print('dociety, przekatna do 10:',[(s,D[s,s],Q[s,s]) for s in range(3,11)])
    with open('plansza_hipoteza7.csv','w') as f:
        w=csv.writer(f); w.writerow(['s\\t']+list(range(2,21)))
        for s in range(2,21): w.writerow([s]+[R[min(s,t),max(s,t)] for t in range(2,21)])
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    C={'z':'#dfe7f1','ok':'#d8efd3','zle':'#f6c9c9','?':'#f3f3f3'}
    def st(k): return 'z' if min(k)==2 or k in Z else '?' if k not in K else 'ok' if K[k][0]<=R[k]<=K[k][1] else 'zle'
    def rys(N,plik,w,fs,kary):
        fig,ax=plt.subplots(figsize=(w,w*1.12),facecolor='white'); fig.subplots_adjust(left=.05,right=.985,top=.885,bottom=.075); ax.set_xlim(1.5,N+.5); ax.set_ylim(N+.5,1.5); ax.set_aspect('equal')
        for s in range(2,N+1):
            for t in range(2,N+1):
                k=(min(s,t),max(s,t)); v=f'{R[k]:,}'.replace(',',' '); ax.add_patch(plt.Rectangle((t-.5,s-.5),1,1,fc=C[st(k)],ec='white',lw=1.5))
                f=fs if len(v)<7 else fs*6.6/len(v)
                ax.text(t,s-.08 if kary and min(k)>2 else s,v,ha='center',va='center',fontsize=f,fontweight='bold' if s==t else 'normal',color='#222')
                if kary and min(k)>2: ax.text(t,s+.3,f'−{P[k]}',ha='center',va='center',fontsize=fs*.62,color='#8a4b00')
        ax.add_patch(plt.Rectangle((4.5,4.5),1,1,fill=False,ec='#111',lw=3)); ax.set_xticks(range(2,N+1)); ax.set_yticks(range(2,N+1)); ax.xaxis.tick_top(); ax.tick_params(length=0,labelsize=fs*.9 if kary else 16); [x.set_visible(False) for x in ax.spines.values()]
        fig.text(.05,.965,'Hipotetyczna plansza: pole = lewe + górne − 7',fontsize=fs*1.35 if kary else 24)
        fig.text(.05,.94,'małe liczby: kara na danym polu' if kary else 'do (20,20)',fontsize=fs*.95 if kary else 17,color='#444')
        import matplotlib.patches as mp; fig.legend(handles=[mp.Patch(color=C[a],label=b) for a,b in (('z','znane dokładnie'),('ok','mieści się w granicach'),('zle','sprzeczne z granicami'),('?','brak porównania'))][:3 if N<=10 else 4],loc='lower center',ncol=3 if N<=10 else 4,frameon=False,fontsize=fs*.85 if kary else 16)
        fig.savefig(plik,dpi=130)
    rys(10,'8_plansza_hipoteza7_do10.png',8.4,13,True); rys(20,'9_plansza_hipoteza7_do20.png',22,16,False)
