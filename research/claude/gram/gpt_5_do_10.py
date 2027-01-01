#!/usr/bin/env python3
"""Claude, 1.01.2027: sprawdzenie raportow GPT 'rzad 5 do 10' i 'macierz i graf' (czesc rachunkowa)."""
import io,contextlib,sys,re,random
from math import isqrt
from itertools import combinations
from fractions import Fraction as F
p=sys.argv[1] if len(sys.argv)>1 else 'GPT_rzad_5_do_10.md'; sys.argv=sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()): from zgodnosc import wady,psd,rzad,det,G
random.seed(1); ok=True
for _ in range(300):
    x,y,z,t=[random.randint(20,130) for _ in range(4)]
    M=[[1,1,1,1,1,1],[1,2,3,4,5,6],[1,3,6,9,14,18],[1,4,9,18,25,y],[1,5,14,25,x,z],[1,6,18,y,z,t]]
    ok&=det(M)==(x-43)*(4*t-300-(y-30)**2)-(2*z-y-82)**2
    N=[[M[i][j] for j in (0,1,2,3,5)] for i in (0,1,2,3,5)]; ok&=det(N)==4*t-300-(y-30)**2
print('wzor na det M6 i minor {1,2,3,4,6}:',ok)
print('najmniejszy |minor| dla R46 36..41, R66 102..160:',min(abs(4*t-300-(y-30)**2) for y in range(36,42) for t in range(102,161)))
kw=lambda n:n>=0 and isqrt(n)**2==n
print('test kwadratow, (R66,R77)=(102,205):')
for d8 in (282,283):
    w=[]
    for b6 in range(36,42):
        D6=108-(b6-30)**2
        for b7 in range(49,59):
            D7=272-(b7-39)**2
            for b8 in range(59,80):
                D8=4*d8-876-(b8-48)**2
                if kw(D6*D7) and kw(D6*D8) and kw(D7*D8): w.append((b6,b7,b8))
    print('  R88 =',d8,'-> (R46,R47,R48) dopuszczalne:',w)
T=open(p).read()
for lit in 'AB':
    blok=T.split(f'### Wariant {lit}')[1]; M=[]
    for l in blok.split('\n'):
        m=re.match(r'\| (\d+) \|(.*)\|$',l)
        if m and len(M)<10: M.append([int(v.strip().strip('*')) for v in m[2].split('|')])
    print('WARIANT',lit,'symetria',all(M[i][j]==M[j][i] for i in range(10) for j in range(10)),'Gram',psd(M),'rzedy',[rzad([r[:n] for r in M[:n]]) for n in range(1,11)],'\n   wady wobec granic/parzystosci/przyrostow:',wady(M))
V=[[1,0,0,0,0,0,0],[1,1,0,0,0,0,0],[1,2,1,0,0,0,0],[1,3,2,2,0,0,0],[1,4,5,1,1,1,0],[1,5,7,5,1,1,0],[1,6,10,6,4,4,0],[1,7,13,7,3,2,1],[1,8,19,11,3,3,0],[1,9,21,15,5,5,0]]
for lit in 'AB':
    W=[v[:] for v in V]
    if lit=='B': W[7]=[1,7,13,8,0,0,0]
    M=[[sum(a*b for a,b in zip(u,v)) for v in W] for u in W]; print('podmiana v5',lit,'R55=',M[4][4],'rzad',rzad(M),'wady',wady(M))
# male rodziny: pelne rozszerzanie
def kl(adj,n,k,czer):
    return [c for c in combinations(range(n),k) if all(((adj[a]>>b)&1)==czer for a,b in combinations(c,2))]
def kanon_klucz(adj,n): # niezmiennik + dokladny test
    return tuple(sorted((bin(adj[v]).count('1'),tuple(sorted(bin(adj[u]).count('1') for u in range(n) if adj[v]>>u&1))) for v in range(n)))
def izo(a,b,n):
    da=[bin(x).count('1') for x in a]; db=[bin(x).count('1') for x in b]; m=[]
    def go(i):
        if i==n: return True
        for v in range(n):
            if v not in m and da[i]==db[v] and all((a[i]>>j&1)==(b[v]>>m[j]&1) for j in range(i)):
                m.append(v)
                if go(i+1): return True
                m.pop()
        return False
    return go(0)
for s,t in ((3,3),(3,4),(3,5)):
    L=[[]]; n=0
    while True:
        nowe={}; kol=0; ker=0
        for adj in L:
            R=[sum(1<<v for v in c) for c in kl(adj,n,s-1,1)]; B=[sum(1<<v for v in c) for c in kl(adj,n,t-1,0)]
            full=(1<<n)-1
            # niezalezne zbiory (r(S)=0) przez rozgalezianie
            St=[0]
            for v in range(n):
                St+= [S|1<<v for S in St if not any((r>>v&1) and (r&~(S|1<<v))==0 for r in R)]
            kol+=len(St)
            for S in St:
                T=full&~S
                if any(b&~T==0 for b in B): continue
                ker+=1
                a=[x|((S>>i&1)<<n) for i,x in enumerate(adj)]+[S]; k=kanon_klucz(a,n+1)
                if not any(izo(a,c,n+1) for c in nowe.setdefault(k,[])): nowe[k].append(a)
        K=[a for v in nowe.values() for a in v]
        if not K: print(f'({s},{t}): wierzch. {n}, klas {len(L)}, kolumn {kol}, rzad {kol-ker}, jadro {ker}, R = {n+1}'); break
        L=K; n+=1
