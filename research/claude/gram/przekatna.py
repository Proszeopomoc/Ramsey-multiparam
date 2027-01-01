#!/usr/bin/env python3
"""Claude, 1.01.2027: hipoteza M. Machury 'przekatna decyduje o rzedzie'."""
from fractions import Fraction as F
from rzad_plansz import rzad,g
from collections import Counter
def M(n,**k):
    def h(i,j):
        i,j=min(i,j),max(i,j); return k.get(f'r{i}{j}',g(i,j))
    return [[h(i,j) for j in range(1,n+1)] for i in range(1,n+1)]
if __name__=='__main__':
    print('\n=== PRZEKATNA ===')
    print('A. zmieniam TYLKO przekatna, reszta prawdziwa; rzad n x n dla wartosci 1..60:')
    for n in (2,3,4,5):
        w={v:rzad(M(n,**{f'r{n}{n}':v})) for v in range(1,61)}; print(f'  ({n},{n}): rzad {n-1} tylko dla',[v for v in w if w[v]<n])
    print('B. ta sama przekatna 1,2,6,18,43, zmieniam pole (4,5):',{v:rzad(M(5,r55=43,r45=v)) for v in range(20,28)})
    print('C. plansza 6x6, wszystkie R(4,6) 36..40, R(5,6) 59..85, R(6,6) 102..160:')
    for x in range(43,47):
        ile=Counter(); dec=0; par=0; zak=[]
        for y in range(36,41):
            for c in range(59,86):
                par+=1; d=F(2*c-82-y,2); b=75+F((y-30)**2,4)
                if x==43:
                    if d: ile[6]+=59
                    else: dec+=1; ile[5]+=59-(b.denominator==1 and 102<=b<=160); ile[4]+=(b.denominator==1 and 102<=b<=160)
                else:
                    f=b+d*d/(x-43); dec+=1
                    if f.denominator==1 and 102<=f<=160: ile[5]+=1; ile[6]+=58; zak.append((y,c,int(f)))
                    else: ile[6]+=59
        # kontrola wzoru wprost na kilku planszach
        for y,c,r in ((36,59,102),(38,60,120),(40,61,102),(39,70,110),(40,80,160)):
            d=F(2*c-82-y,2); e=(x-43)*(r-75-F((y-30)**2,4))-d*d; k=rzad(M(6,r55=x,r46=y,r56=c,r66=r)); assert (k==6)==(e!=0),(x,y,c,r)
        print(f'  R(5,5)={x}: R(6,6) ma wplyw na rzad w {dec} z {par} par (R46,R56); rzedy',dict(ile),'| przyklady rzedu 5 (R46,R56,R66):',zak[:4],len(zak))
