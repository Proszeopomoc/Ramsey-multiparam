# Splot zredukowany do liczenia punktów przecięcia na JEDNYM płaskim rysunku (rzut na płaszczyznę xy).
# lk(T1,T2) = ½ Σ znaków skrzyżowań między T1 i T2; po zsumowaniu po wszystkich parach:
# Σ lk = ½ Σ_{skrzyżowania c krawędzi e,f} ε_c · N(e,f), gdzie N(e,f) = liczba par rozłącznych trójkątów z e w jednym i f w drugim.
import itertools
from fractions import Fraction
P=[(-52,255,-236),(-453,-717,-619),(774,385,-987),(-308,29,-51),(839,238,-835),(-316,135,917),(262,433,-917),(491,-224,-654)]
part=[0,0,0,1,1,1,2,2]
E=[(i,j) for i,j in itertools.combinations(range(8),2) if part[i]!=part[j]]
T=[t for t in itertools.combinations(range(8),3) if len({part[v] for v in t})==3]
pairs=[(a,b) for a,b in itertools.combinations(T,2) if not set(a)&set(b)]
def N(e,f):
    c=0
    for a,b in pairs:
        ea={tuple(sorted(x)) for x in itertools.combinations(a,2)}; eb={tuple(sorted(x)) for x in itertools.combinations(b,2)}
        if (e in ea and f in eb) or (f in ea and e in eb): c+=1
    return c
def cross(e,f):
    (p,q),(r,s)=[(P[e[0]],P[e[1]]),(P[f[0]],P[f[1]])]
    d=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    if (d(p,q,r)>0)==(d(p,q,s)>0) or (d(r,s,p)>0)==(d(r,s,q)>0): return 0
    # punkt przecięcia w rzucie i wysokości z obu odcinków
    t=Fraction(d(r,s,p),d(r,s,p)-d(r,s,q)); u=Fraction(d(p,q,r),d(p,q,r)-d(p,q,s))
    z1=p[2]+t*(q[2]-p[2]); z2=r[2]+u*(s[2]-r[2])
    over,under=((p,q),(r,s)) if z1>z2 else ((r,s),(p,q))
    a,b=over; c_,dd=under
    v1=(b[0]-a[0],b[1]-a[1]); v2=(dd[0]-c_[0],dd[1]-c_[1])
    return 1 if v1[0]*v2[1]-v1[1]*v2[0]>0 else -1
tot=Fraction(0); lic=0
for e,f in itertools.combinations(E,2):
    if set(e)&set(f): continue
    c=cross(e,f)
    if c: lic+=1; tot+=Fraction(c*N(e,f),2)
print('skrzyżowań rozłącznych krawędzi na rysunku:',lic,' Σ lk ze wzoru:',tot)
