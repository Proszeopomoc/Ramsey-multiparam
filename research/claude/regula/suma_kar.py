#!/usr/bin/env python3
"""Claude, 1.01.2027: regula M. Machury 'suma kar minus dwa ostatnie pola' w kilku rozumieniach, na znanych polach (prawdziwi sasiedzi)."""
R={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25}
def r(i,j): i,j=min(i,j),max(i,j); return 1 if i==1 else j if i==2 else R[i,j]
def k(i,j): return 0 if min(i,j)<3 else r(i-1,j)+r(i,j-1)-r(i,j)
from math import comb
def dz(i,j): return comb(i+j-2,i-1)-r(i,j)          # kary odziedziczone razem (wazone drogami)
def S(s,t): return sum(k(i,j) for i in range(3,s+1) for j in range(3,t+1) if (i,j)!=(s,t))
W={'suma kar na planszy - kary dwoch ostatnich pol':lambda s,t:S(s,t)-k(s-1,t)-k(s,t-1),
'|suma kar na planszy - suma dwoch ostatnich pol|':lambda s,t:abs(S(s,t)-r(s-1,t)-r(s,t-1)),
'suma kar z drogami - kary dwoch ostatnich pol':lambda s,t:dz(s-1,t)+dz(s,t-1)-k(s-1,t)-k(s,t-1),
'|suma kar z drogami - suma dwoch ostatnich pol|':lambda s,t:abs(dz(s-1,t)+dz(s,t-1)-r(s-1,t)-r(s,t-1)),
'suma kar na planszy':S,'suma kar dwoch ostatnich pol':lambda s,t:k(s-1,t)+k(s,t-1)}
P=sorted(R); print('prawdziwe kary',[k(*x) for x in P],P)
for n,f in W.items(): v=[f(*x) for x in P]; print(f'{n}: {v} trafia {sum(a==k(*x) for a,x in zip(v,P))} z 9')
