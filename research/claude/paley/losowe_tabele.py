"""Claude, 2.01.2027 (watpliwosc M. Machury: czy to nie wychodzi z dowolnych, chaotycznych tabel?). WSZYSTKIE tabele (3,3),(3,4),(3,5),(4,4),(4,5) dopuszczone przez proste reguly:
R<=lewe+gorne (-1 gdy oba parzyste), R(s,t)>=R(s,t-1)+2s-3. Ile ma: calkowite wektory z jedna nowa wspolrzedna na wiersz; ile ma jeszcze zero nowego wymiaru przy 5 w dozwolonym przedziale?"""
from math import isqrt
from fractions import Fraction as F
from collections import Counter
def zak(s,t,L,T): return range(max(T+2*s-3,L+2*t-3),L+T-(L%2==0 and T%2==0)+1)
kw=lambda x:x>=0 and isqrt(x)**2==x
N=Cn=K=Z=ZK=0;d4=Counter();roz=Counter()
for a in zak(3,3,3,3):
  for b in zak(3,4,4,a):
    for c in zak(3,5,5,b):
      for d in zak(4,4,b,b):
        for e in zak(4,5,c,d):
          N+=1; p3=a-5; u4=b-7;u5=c-9 # po zdjeciu dwoch warstw: L'=R-1-(s-1)(t-1)
          if p3<=0: continue
          D4=F(d-10)-F(u4*u4,p3); w=F(e-13)-F(u4*u5,p3)
          if D4<=0: continue
          x=F(17)+F(u5*u5,p3)+w*w/D4; prz=zak(5,5,e,e); Cn+=1
          wp=x.denominator==1 and x in prz; Z+=wp
          cal=kw(p3) and D4.denominator==1 and kw(int(D4)) and w.denominator==1 and int(w)%isqrt(int(D4))==0; K+=cal; ZK+=cal and wp; d4[str(D4)]+=1
          if (a,b,c,d,e)==(6,9,14,18,25): print('prawdziwa: nowy wymiar przy 4 =',D4,', zero przy 5 dla x =',x,cal,wp)
print(f'dozwolonych tabel {N}, z dodatnimi wymiarami {Cn}; calkowite wektory {K} ({100*K/Cn:.0f}%); zero przy 5 jest liczba calkowita z dozwolonego przedzialu {Z} ({100*Z/Cn:.0f}%); oba naraz {ZK} ({100*ZK/Cn:.0f}%)')
