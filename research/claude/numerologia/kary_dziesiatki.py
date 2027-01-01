#!/usr/bin/env python3
"""Claude, 1.01.2027: obserwacja M. Machury: niska kara (ładunek) przy liczbach 0-9, wyższa przy 10-19.
Granice R(3,t), R(4,6): Radziszowski DS1.18; R(3,10)<=41, R(4,6)<=40: nowsze. kara = lewe + gorne - R."""
R={(3,t):(v,v) for t,v in zip(range(3,10),(6,9,14,18,23,28,36))}
R|={(3,10):(40,41),(3,11):(47,50),(3,12):(53,59),(3,13):(60,68),(3,14):(67,77),(3,15):(74,87),(3,16):(82,97),(3,17):(92,109),(3,18):(99,120),(3,19):(106,132),(4,4):(18,18),(4,5):(25,25),(4,6):(36,40),(5,5):(43,46)}
def r(i,j): i,j=min(i,j),max(i,j); return (j,j) if i==2 else R[(i,j)]
print("pole  lewe/gorne  mniejszy sasiad  wartosc R  kara (od..do)")
for (i,j),(a,b) in R.items():
    p,q=r(i-1,j),r(i,j-1); print((i,j),p,q,min(p[0],q[0]),(a,b),(max(0,p[0]+q[0]-b),p[1]+q[1]-a))
s=sum(range(3,10))+3-36; print("wiersz 3, t=3..9: suma kar",s,"srednia",round(s/7,2))
lo,hi=sum(range(10,20))+36-132,sum(range(10,20))+36-106; print("wiersz 3, t=10..19: suma kar od",lo,"do",hi,"srednia od",lo/10,"do",hi/10)
