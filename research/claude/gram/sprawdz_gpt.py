#!/usr/bin/env python3
"""Claude, 1.01.2027: niezalezne sprawdzenie tabel GPT (model Grama rzedu 4) na ulamkach + granice + kontrola."""
import sys,re
from fractions import Fraction as F
G={}
for l in open('granice.txt'): a,b,x,y=map(int,l.split()); G[a,b]=G[b,a]=(x,y)
ZN={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25}
for k,v in ZN.items(): G[k]=G[k[::-1]]=(v,v)
def det(M):
    M=[[F(x) for x in r] for r in M];n=len(M);d=F(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]),None)
        if p is None:return F(0)
        if p!=i:M[i],M[p]=M[p],M[i];d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i];M[r]=[u-f*v for u,v in zip(M[r],M[i])]
    return d
def M5(x,r45=25,r35=14,r44=18): return [[1,1,1,1,1],[1,2,3,4,5],[1,3,6,9,r35],[1,4,9,r44,r45],[1,5,r35,r45,x]]
print('det M(x), x=43..46:',[int(det(M5(x))) for x in range(43,47)])
def zero(*a): d0,d1=det(M5(0,*a)),det(M5(1,*a)); return -d0/(d1-d0)
print('zero wyznacznika:',zero())
if len(sys.argv)>1:
    T=re.split(r'\n## ',open(sys.argv[1]).read()); S=[t for t in T if re.match(r'[ABC] ·',t)]
    for t in S:
        R=[]
        for l in t.split('\n'):
            m=re.match(r'\| (\d+) \|(.*)\|$',l)
            if m: R.append([F(x.strip().strip('*').replace(',','.')) for x in m[2].split('|')])
        assert len(R)==20 and all(len(r)==20 for r in R)
        v=[(1,n-1,R[2][n-1]-2*n+1,(R[3][n-1]+n-2*R[2][n-1])/2) for n in range(1,21)]
        ok=sum(sum(p*q for p,q in zip(v[i],v[j]))==R[i][j] for i in range(20) for j in range(20))
        g=lambda i,j:R[i-1][j-1]
        poza=[(i,j) for i in range(5,21) for j in range(i,21) if (i,j) in G and not G[i,j][0]<=g(i,j)<=G[i,j][1]]
        ile=sum((i,j) in G for i in range(5,21) for j in range(i,21))
        mon=[(i,j) for i in range(2,21) for j in range(1,21) if g(i,j)<g(i-1,j)]
        kar=[(i,j) for i in range(3,21) for j in range(i,21) if g(i-1,j)+g(i,j-1)<g(i,j)]
        print(f'\n{t[:28]!r}: zgodnych pol {ok}/400; poza granicami {len(poza)} z {ile} pol z granica:',poza[:14]); print('  maleje:',mon[:5],'ujemna kara:',kar[:8],len(kar))
print('\nTA SAMA REGULA na znanych liczbach (rzad n-1):')
K=[[1,1,1,1,1],[1,2,3,4,5],[1,3,6,9,14],[1,4,9,18,25]]
def pred(r,i,j): # wartosc pola z pierwszych r wierszy
    A=[[K[a][b] if a<=b else K[b][a] for b in range(r)] for a in range(r)]
    val=lambda a,c:1 if a==1 else c if a==2 else ZN.get((min(a,c),max(a,c))) if a>=3 and c>=3 else (1 if c==1 else a)
    B=lambda x:[row[:]+[val(k+1,j)] for k,row in enumerate(A)]+[[val(i,c+1) for c in range(r)]+[x]]
    d0,d1=det(B(0)),det(B(1)); return -d0/(d1-d0)
for r in (1,2,3):
    print(' rzad',r,{(i,j):(str(pred(r,i,j)),ZN[i,j]) for (i,j) in ZN if i>r})
print('\nKONTROLA: falszywe R(4,5) -> zero wyznacznika:',{r:str(zero(r)) for r in range(19,31)})
print('falszywe R(3,5):',{r:str(zero(25,r)) for r in range(11,18)}); print('falszywe R(4,4):',{r:str(zero(25,14,r)) for r in range(15,22)})
print('\nWIERSZ 5 przy R(5,5)=43 i rzedzie 4: R(5,t)=2-11t/2+4R(3,t)+R(4,t)/2, zakres modelu / znany zakres')
for t in range(6,21):
    a,b,c=G[3,t],G.get((4,t)),G.get((5,t))
    if b and c:
        dob=[(x,y,F(4-11*t+8*x+y,2)) for x in range(a[0],a[1]+1) for y in range(b[0],b[1]+1)]
        dob=[z for z in dob if z[2].denominator==1 and c[0]<=z[2]<=c[1] and z[2]>=z[1]+2*t-3]
        print(t,'model',2-F(11*t,2)+4*a[0]+F(b[0],2),'-',2-F(11*t,2)+4*a[1]+F(b[1],2),'znane',c,'| dozwolone R(4,t):',(min(z[1] for z in dob),max(z[1] for z in dob)) if dob else 'BRAK',' R(5,t):',(min(z[2] for z in dob).numerator,max(z[2] for z in dob).numerator) if dob else 'BRAK')
