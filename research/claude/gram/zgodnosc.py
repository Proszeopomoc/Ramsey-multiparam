#!/usr/bin/env python3
"""Claude, 1.01.2027: czy rzad/Gram zgadza sie z udowodnionymi wlasnosciami z preprintu. c = ladunek (kara), D_n = nadwyzka przekatnej."""
import io,contextlib,sys,random,ast
from fractions import Fraction as F
with contextlib.redirect_stdout(io.StringIO()):
    from rzad_plansz import det,rzad
    sys.argv=sys.argv[:1]; from sprawdz_gpt import G
from szosty_psd import psd
def D(M): n=len(M); return det(M)/det([r[:n-1] for r in M[:n-1]])
def z_kar(n,c):
    R=[[1]*(n+1) for _ in range(n+1)]
    for s in range(2,n+1):
        for t in range(2,n+1): R[s][t]=R[s-1][t]+R[s][t-1]-c.get((min(s,t),max(s,t)),0)
    return [r[1:] for r in R[1:]]
print('1. WZORY NA NADWYZKE (sprawdzone wprost z wyznacznikow)')
ok=all(D(z_kar(4,{(3,4):a,(4,4):b}))==1+4*a-a*a-b for a in range(5) for b in range(8)); print('  D4 = 1 + 4c(3,4) - c(3,4)^2 - c(4,4):',ok)
ok=all(D(z_kar(5,{(3,4):1,(4,5):a,(5,5):b}))==8-F((a-5)**2,4)-b for a in range(12) for b in range(10)); print('  D5 = 8 - (c(4,5)-5)^2/4 - c(5,5):',ok)
print('  prawdziwe: D4 =',D(z_kar(4,{(3,4):1})),'bez kary w (3,4): ',D(z_kar(4,{})),'; D5 dla c(5,5)=0..8:',[int(D(z_kar(5,{(3,4):1,(4,5):7,(5,5):b}))) for b in range(9)])
print('2. (6,6) przy 43 i Gramie: R(6,6) <= 2R(5,6), minus 1 gdy R(5,6) parzyste')
for y in (36,38,40):
    r=41+y//2; g=2*r-(r%2==0); b=75+(y-30)**2//4; print(f'  R(4,6)={y} R(5,6)={r} R(6,6) od 102 do {g}; z^2 od {102-b} do {g-b}; calkowite z',[z for z in range(20) if 102<=b+z*z<=g])
def wady(M):
    w=[]
    for s in range(3,len(M)+1):
        for t in range(s,len(M)+1):
            p,q,r=M[s-2][t-1],M[s-1][t-2],M[s-1][t-1]; k=p+q-r
            if k<0: w.append(('kara<0',s,t))
            if p%2==0 and q%2==0 and k<1: w.append(('parzystosc',s,t))
            if (s,t) in G and not G[s,t][0]<=r<=G[s,t][1]: w.append(('granica',s,t))
            if r-q<2*s-3 or (s>3 and r-p<2*t-3): w.append(('przyrost',s,t))
    return w
print('3. WCZESNIEJSZE PRZYKLADY 10x10 - wady:')
T=open('wynik_szosty_wymiar.txt').read().split('R(5,5)=')[2:]
for b in T: print('  ',b[:2],wady([ast.literal_eval(l.strip()) for l in b.split('\n') if l.strip().startswith('[')]))
print('4. NOWE PRZYKLADY z parzystoscia:')
random.seed(7)
def szukaj(x,N=10,proby=60000):
    for n in range(proby):
        w=random.random(); R={}
        g=lambda i,j:1 if min(i,j)==1 else max(i,j) if min(i,j)==2 else R[min(i,j),max(i,j)]
        def jedno():
            for s in range(3,N+1):
                for t in range(s,N+1):
                    p,q=g(s-1,t),g(s,t-1); lo,hi=G[s,t]; lo=max(lo,q+2*s-3,p+2*t-3 if s>3 else 0); hi=min(hi,p+q-(p%2==0 and q%2==0))
                    if (s,t)==(5,5): lo=hi=x
                    elif s==5 and x==43:
                        v=F(4-11*t+8*g(3,t)+g(4,t),2)
                        if v.denominator>1 or not lo<=v<=hi: return False
                        lo=hi=int(v)
                    if lo>hi: return False
                    v=(hi if random.random()<.8 else random.randint(lo,hi)) if s==t>5 else round(lo*(hi/lo)**min(1,max(0,random.gauss(w*.5,.2))))
                    if s==4 and x==43 and (v-t)%2: v=v+1 if v<hi else v-1
                    if not lo<=v<=hi: return False
                    R[s,t]=v
            return True
        if jedno():
            M=[[g(i,j) for j in range(1,N+1)] for i in range(1,N+1)]
            if psd(M): return n+1,M
for x in (43,44,45,46):
    w=szukaj(x); print(f'  R(5,5)={x}:',('proba %d, rzad %d, wady %s, przekatna %s'%(w[0],rzad(w[1]),wady(w[1]),[w[1][i][i] for i in range(10)])) if w else 'nie znaleziono')
    if w: [print('    ',r) for r in w[1]]
print('5. PLANSZE Z PREPRINTU: pierwszy rozmiar, przy ktorym nie sa Gramem')
R=[[1]*20 for _ in range(20)]
for i in range(1,20):
    for j in range(1,20): a,b=R[i-1][j],R[i][j-1]; R[i][j]=a+b-(i>1 and j>1 and a%2==0 and b%2==0)
print('  sama parzystosc (twierdzenie Szachownica):',next((n for n in range(1,21) if not psd([r[:n] for r in R[:n]])),None))
import csv,glob
for f in sorted(glob.glob('../tabela20/plansza*.csv')):
    try:
        M=[[int(float(x)) for x in r[1:]] for r in csv.reader(open(f)) if r and r[0].strip().isdigit()]
        M=[r[:len(M)] for r in M]; d=5
        if len(M) and M[0][0]==1: print('  ',f.split('/')[-1],'R55,R56=',M[4][4],M[4][5],'nie-Gram od',next((n for n in range(1,len(M)+1) if not psd([r[:n] for r in M[:n]])),None))
        else: print('  ',f.split('/')[-1],'inny uklad',M[0][:4] if M else '')
    except Exception as e: print('  ',f.split('/')[-1],'nieczytane',e)
