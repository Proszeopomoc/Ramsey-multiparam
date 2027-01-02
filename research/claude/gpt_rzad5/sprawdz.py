"""Sprawdzenie pliku GPT 'Ramsey_proba_rzedu_5' (2.01.2027). Bez czesci z grafem Exoo."""
from sympy import Matrix,symbols,expand
x,y,z,t=symbols('x y z t')
def M(x,y,z,t): return Matrix([[1,1,1,1,1,1],[1,2,3,4,5,6],[1,3,6,9,14,18],[1,4,9,18,25,y],[1,5,14,25,x,z],[1,6,18,y,z,t]])
L=M(43,36,59,102);w=Matrix([4,-11,8,1,-2,0])
print('dolne granice: rzad 5x5 =',L[:5,:5].rank(),' rzad 6x6 =',L.rank(),' Lw=',list(L*w),' minor',L.extract([0,1,2,3,5],[0,1,2,3,5]).det())
print('inne t:',{M(43,36,59,q).rank() for q in range(102,161)},' t=84:',M(43,36,59,84).rank())
P=4*t-300-(y-30)**2;Q=2*z-82-y
print('Mw =',list(M(x,y,z,t)*w),' wyznacznik = (x-43)P-Q^2:',expand(M(x,y,z,t).det()-((x-43)*P-Q**2))==0,' minor = P:',expand(M(x,y,z,t).extract([0,1,2,3,5],[0,1,2,3,5]).det()-P)==0)
from collections import defaultdict
Z=defaultdict(list)
for X in range(43,47):
    for Y in range(36,41):
        for zz in range(59,86):
            for T in range(102,161):
                if (X-43)*(4*T-300-(Y-30)**2)==(2*zz-82-Y)**2: Z[zz].append((X,Y,T))
for zz in sorted(Z):
    s=sorted({(a,b) if a==43 else (a,b,c) for a,b,c in Z[zz]});print(' rzad 5 przy R56 =',zz,':',s[:8],'...' if len(s)>8 else '',len(s))
for a in (0,1):
    V=Matrix([[1,0,0,0,0,0,0],[1,1,0,0,0,0,0],[1,2,1,0,0,0,0],[1,3,2,2,0,0,0],[1,4,5,1,0,a,0],[1,5,7,4,4,0,0],[1,6,10,5,7,0,1]]);G=V*V.T;n=7;ok=True
    for i in range(2,n):
        for j in range(2,n):
            l,g=G[i-1,j],G[i,j-1]; ok&= max(l,g)<G[i,j]<=l+g-(l%2==0 and g%2==0)
    print('model a =',a,'R55,R46,R56,R66 =',G[4,4],G[3,5],G[4,5],G[5,5],'wiersz 7',list(G[6,:]),'reguly',ok,'rzedy 5x5,6x6:',G[:5,:5].rank(),G[:6,:6].rank())
