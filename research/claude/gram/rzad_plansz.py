#!/usr/bin/env python3
"""Claude, 1.01.2027: hipoteza M. Machury 'rzad wymusza wielkosc planszy'. Rzad kazdej planszy s x t, ktora krawedz go zmienia."""
from fractions import Fraction as F
def rzad(M):
    M=[[F(x) for x in r] for r in M];r=0
    for c in range(len(M[0])):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(r+1,len(M)):
            f=M[i][c]/M[r][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return r
ZN={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25}
def g(i,j,x=None):
    i,j=min(i,j),max(i,j); return 1 if i==1 else j if i==2 else x if (i,j)==(5,5) else ZN.get((i,j))
print('ZNANE PLANSZE (bez zadnych zalozen)')
for s in range(1,6):
    w=[]
    for t in range(1,10):
        M=[[g(i,j) for j in range(1,t+1)] for i in range(1,s+1)]
        w.append(str(rzad(M)) if all(v is not None for r in M for v in r) else '?')
    print(' wysokosc',s,'| szerokosc 1..9 -> rzad',' '.join(w))
print('5x5:',{x:rzad([[g(i,j,x) for j in range(1,6)] for i in range(1,6)]) for x in range(40,50)})
print('\nWARTOSC ZAKAZANA przez pelny rzad (jedyna, przy ktorej rzad nie rosnie):')
def det(M):
    M=[[F(x) for x in r] for r in M];d=F(1)
    for i in range(len(M)):
        p=next((r for r in range(i,len(M)) if M[r][i]),None)
        if p is None:return F(0)
        if p!=i:M[i],M[p]=M[p],M[i];d=-d
        d*=M[i][i]
        for r in range(i+1,len(M)):
            f=M[r][i]/M[i][i];M[r]=[a-f*b for a,b in zip(M[r],M[i])]
    return d
for n in range(2,6):
    def m(y): return [[y if i==j==n else g(i,j) for j in range(1,n+1)] for i in range(1,n+1)]
    d0,d1=det(m(0)),det(m(1)); print(f'  ({n},{n}): {-d0/(d1-d0)}; prawdziwa', g(n,n,'43-46'))
def plansza(par,N=20):
    R=[[1]*N for _ in range(N)]
    for i in range(1,N):
        for j in range(1,N):
            a,b=R[i-1][j],R[i][j-1]; R[i][j]=a+b-(1 if par and i>1 and j>1 and a%2==0 and b%2==0 else 0)
    return R
for nazwa,par in(('bez kar (drogi)',0),('z sama kara parzystosci',1)):
    R=plansza(par); print('\nPLANSZA',nazwa,': rzad n x n, n=1..20:',[rzad([r[:n] for r in R[:n]]) for n in range(1,21)]); print('  wyznaczniki:',[int(det([r[:n] for r in R[:n]])) for n in range(1,13)])
    print('  plansze, gdzie rzad < krotszej krawedzi:',[(s,t) for s in range(1,21) for t in range(1,21) if rzad([r[:t] for r in R[:s]])<min(s,t)][:10])
import ast,re
T=open('wynik_szosty_wymiar.txt').read().split('R(5,5)=')[2:]
print('\nPRZYKLADOWE TABELE 10x10: rzad 5 x t dla t=5..10 oraz n x n dla n=1..10')
for b in T:
    M=[ast.literal_eval(l.strip()) for l in b.split('\n') if l.strip().startswith('[')]
    print('  R(5,5)=',b[:2],[rzad([r[:t] for r in M[:5]]) for t in range(5,11)],[rzad([r[:n] for r in M[:n]]) for n in range(1,11)])
