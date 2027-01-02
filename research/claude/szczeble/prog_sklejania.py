"""Claude, 2.01.2027 (M. Machura: co z teoria trzech skladnikow kary?). kara = parzystosc + liczenie + sklejanie. Czy o trzecim skladniku decyduje sam ZAPAS liczenia?
Zapas wzgledny = max_d [e_cz(A)+e_nb(B)-g] / C(n-1,2). Dane: e(3,7,n), e(3,8,n), e(3,9,n): Goedgebeur-Radziszowski arXiv:1210.5826, tab. 3-4; E(4,5,20..24): Angeltveit-McKay arXiv:2409.15709;
E(4,5,17..19), e(4,5,m): McKay-Radziszowski 1995 (dla 17-19 tylko gorne granice, wiec zapas moze byc zawyzony)."""
import io,contextlib
from math import comb
with contextlib.redirect_stdout(io.StringIO()):
    from szczeble import zak,E,r,R
def wp(t,n0,L):
    for i,e in enumerate(L):
        x=E.get((3,t,n0+i));E[3,t,n0+i]=(e,x[1] if x else None)
wp(7,16,[20,25,30,37,44,51,60]);wp(8,20,[30,35,42,49,56,65,73,85]);wp(9,25,[46,52,61,68,77,86,95,104,118,129,140])
for l in open('../zapas/granice_literatura.txt'):
    if l[0]!='#':
        a,b,c=map(int,l.split());E[4,5,a]=(b,{20:100,21:107}.get(a,c))
R[5,5]=43;R[3,10]=41;R[4,6]=40
def z(s,t,n,p,q):
    b=None
    for d in range(max(0,n-q),min(n-1,p-1)+1):
        m=n-1-d
        try: A=zak(s-1,t,d)[1];B=comb(m,2)-zak(s,t-1,m)[0] if s<=t-1 else zak(t-1,s,m)[1]
        except TypeError: continue
        if A is None or B is None: continue
        h=A+B-((n-1)*(n-2)/2-1.5*d*m)
        if b is None or h>b[0]:b=(h,d)
    return b
W=[]
for (s,t),od,ist in (((3,3),0,5),((3,4),0,8),((3,5),0,13),((3,6),0,17),((3,7),0,22),((3,8),0,27),((3,9),0,35),((4,4),0,17),((4,5),0,24),((5,5),0,42),((3,10),0,39),((4,6),0,35)):
    p,q=r(s-1,t),r(s,t-1);o=[]
    for n in range(p+q-1,ist-1,-1):
        h=z(s,t,n,p,q)
        if h is None:o.append(f'{n}:brak');continue
        w=100*h[0]/max(1,comb(n-1,2));o.append(f'{n}:{w:.2f}%');W.append((s,t,n,w,n<=ist))
    print((s,t),'istnieje do',ist,'|',' '.join(o))
zn={(3,4),(3,6),(3,7),(3,8),(3,9),(4,5)}
print('ISTNIEJE (pola z kara):',sorted((round(w,2),(s,t,n)) for s,t,n,w,i in W if i and (s,t) in zn))
print('GINIE mimo zapasu>=0:',sorted(((round(w,2),(s,t,n)) for s,t,n,w,i in W if not i and (s,t) in zn and w>=0),reverse=True))
