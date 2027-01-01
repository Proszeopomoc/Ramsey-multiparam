#!/usr/bin/env python3
"""Claude, 1.01.2027: metoda (suma-parzystosc) wobec znanych granic (Radziszowski DS1.18, tabele Ia/Ib) + rysunek."""
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from metoda import tabela
M=tabela()
K={(3,3):(6,6),(3,4):(9,9),(3,5):(14,14),(3,6):(18,18),(3,7):(23,23),(3,8):(28,28),(3,9):(36,36),(3,10):(40,41),
(4,4):(18,18),(4,5):(25,25),(4,6):(36,40),(4,7):(49,58),(4,8):(59,79),(4,9):(73,105),(4,10):(92,135),
(5,5):(43,46),(5,6):(59,85),(5,7):(80,133),(5,8):(101,193),(5,9):(133,282),(5,10):(149,381),
(6,6):(102,160),(6,7):(115,270),(6,8):(134,423),(6,9):(183,651),(6,10):(204,944),(7,7):(205,492),(7,8):(219,832),(7,9):(252,1368),(7,10):(292,2119),
(8,8):(282,1518),(8,9):(329,2662),(8,10):(343,4402),(9,9):(565,4956),(9,10):(581,8675),(10,10):(798,16064)}
print("pole metoda  znane  brakujaca_kara(od..do)  procent(od..do)")
for (s,t),(a,b) in K.items():
    m=M[s,t]; assert m>=b; print((s,t),m,f'{a}-{b}' if a<b else a,f'{m-b}..{m-a}',f'{100*(m-b)/m:.0f}..{100*(m-a)/m:.0f}%')
fig=plt.figure(figsize=(8,17),facecolor='white')
ax=fig.add_axes([.07,.525,.88,.414]); ax.set_xlim(2.5,20.5); ax.set_ylim(20.5,2.5); ax.set_aspect('equal')
for s in range(3,21):
    for t in range(3,21): ax.add_patch(plt.Rectangle((t-.5,s-.5),1,1,fc='#3b2f2a' if (s+t)%2 else '#f3ead7',ec='white',lw=.5))
ax.add_patch(plt.Rectangle((4.5,4.5),1,1,fill=False,ec='#d1495b',lw=3)); ax.set_xticks(range(3,21)); ax.set_yticks(range(3,21)); ax.tick_params(length=0,labelsize=11); ax.xaxis.tick_top(); [x.set_visible(False) for x in ax.spines.values()]
fig.text(.05,.982,'Gdzie metoda odejmuje karę 1: ciemne pola, aż do (20,20)',fontsize=15.5); fig.text(.05,.966,'(czerwona ramka: pole (5,5), tam metoda nie odejmuje nic)',fontsize=12,color='#444')
ax=fig.add_axes([.07,.035,.88,.414]); ax.set_xlim(2.5,10.5); ax.set_ylim(10.5,2.5); ax.set_aspect('equal'); cm=plt.get_cmap('YlOrRd')
for s in range(3,11):
    for t in range(3,11):
        if t<s: continue
        a,b=K[s,t]; m=M[s,t]; p=(m-b)/m; ax.add_patch(plt.Rectangle((t-.5,s-.5),1,1,fc=cm(p*.95),ec='white',lw=2)); c='white' if p>.5 else '#222'
        ax.text(t,s-.2,f'{m}',ha='center',va='center',fontsize=13,fontweight='bold',color=c); ax.text(t,s+.1,f'{a}' if a==b else f'{a}–{b}',ha='center',va='center',fontsize=9.5 if b<10000 else 8.5,color=c)
        ax.text(t,s+.34,'zgodne' if p==0 else f'−{100*p:.0f}%',ha='center',va='center',fontsize=9.5,color=c)
ax.set_xticks(range(3,11)); ax.set_yticks(range(3,11)); ax.tick_params(length=0,labelsize=12); ax.xaxis.tick_top(); [x.set_visible(False) for x in ax.spines.values()]
fig.text(.05,.492,'Ile metodzie brakuje do prawdy',fontsize=15.5); fig.text(.05,.475,'grubo: metoda; pod spodem: znana wartość lub przedział; na dole: ile % co najmniej trzeba jeszcze odjąć',fontsize=10.5,color='#444')
fig.savefig('7_tabela_do_20.png',dpi=130)
