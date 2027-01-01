#!/usr/bin/env python3
"""Claude, 1.01.2027: pomysl M. Machury - przy 6 wchodzi nowy wymiar. Co wychodzi dla (6,6) i czy da sie isc dalej do 10x10."""
import sys; sys.argv=sys.argv[:1]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from sprawdz_gpt import *
import random
print('R(5,5)=43. y=R(4,6): R(5,6) wymuszone, R(6,6) bez nowego wymiaru, potrzebny kwadrat nowej wspolrzednej na 102..160')
for y in range(36,41):
    b=75+F((y-30)**2,4); c=41+F(y,2); print(y,'R(5,6)=',c,'| R(6,6)=',b,'+ z^2 | z^2 od',102-b,'do',160-b,'| calkowite z:',[z for z in range(0,10) if 102<=b+z*z<=160 and b.denominator==1 and c.denominator==1])
def rzad(M):
    M=[[F(x) for x in r] for r in M];r=0
    for c in range(len(M)):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(r+1,len(M)):
            f=M[i][c]/M[r][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return r
def tab6(x,y,c,r): 
    M=M5(x); k=[1,6,18,y,c]; return [M[i]+[k[i]] for i in range(5)]+[k+[r]]
print('rzad 6x6: x=43,y=40,c=61,r=100 ->',rzad(tab6(43,40,61,100)),'; r=102 ->',rzad(tab6(43,40,61,102)),'; x=44, r=102 ->',rzad(tab6(44,40,61,102)))
def psd(M): # dokladnie, LDL na ulamkach
    M=[[F(x) for x in r] for r in M]; n=len(M)
    for i in range(n):
        d=M[i][i]
        if d<0: return False
        if d==0:
            if any(M[i][j] for j in range(i,n)): return False
            continue
        for r in range(i+1,n):
            f=M[r][i]/d
            if f: M[r]=[a-f*b for a,b in zip(M[r],M[i])]
    return True
random.seed(5)
def probuj(x,N=10,proby=20000):
    for n in range(proby):
        w=random.random(); R={}
        g=lambda i,j:1 if min(i,j)==1 else max(i,j) if min(i,j)==2 else R[min(i,j),max(i,j)]
        ok=True
        for s in range(3,N+1):
            for t in range(s,N+1):
                lo,hi=G[s,t]; lo=max(lo,g(s,t-1)+2*s-3,g(s-1,t)+2*t-3 if s>3 else 0); hi=min(hi,g(s-1,t)+g(s,t-1))
                if (s,t)==(5,5): lo=hi=x
                elif s==5 and x==43:
                    q=F(4-11*t+8*g(3,t)+g(4,t),2)
                    if q.denominator>1 or not lo<=q<=hi: ok=False;break
                    lo=hi=int(q)
                if lo>hi: ok=False;break
                if s==t>5: v=hi if random.random()<.7 else random.randint(lo,hi)
                else: v=round(lo*(hi/lo)**min(1,max(0,random.gauss(w*.5,.2))))
                if s==4 and x==43 and (v-t)%2: v=v+1 if v<hi else v-1
                if not lo<=v<=hi: ok=False;break
                R[s,t]=v
            if not ok: break
        if ok:
            M=[[g(i,j) for j in range(1,N+1)] for i in range(1,N+1)]
            if psd(M): return n+1,M
    return None
for x in (43,44,45,46):
    w=probuj(x); print(f'\nR(5,5)={x}: tabela 10x10 calkowita, w znanych granicach, Grama:', 'ZNALEZIONA po %d probach, rzad %d'%(w[0],rzad(w[1])) if w else 'nie znaleziona')
    if w: [print('  ',r) for r in w[1]]
