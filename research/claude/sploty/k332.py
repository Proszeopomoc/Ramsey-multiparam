import itertools, random, sys
sys.path.insert(0,'/tmp/tl'); from tl import lk2
A=[0,1,2];B=[3,4,5];C=[6,7]
pairs=[((a,b,6),(a2,b2,7)) for a in A for b in B for a2 in A for b2 in B if a!=a2 and b!=b2]
print('par rozłącznych trójkątów:',len(pairs))
best=None
for s in range(4000):
    r=random.Random(s); P=[(r.randint(-1000,1000),r.randint(-1000,1000),r.randint(-1000,1000)) for _ in range(8)]
    L=[p for p in pairs if lk2(P,p[0],p[1])]
    if best is None or len(L)<len(best[1]): best=(P,L)
P,L=best
print('najmniej splecionych par w losowych ułożeniach prostoliniowych:',len(L))
print('współrzędne:',P); print('spleciona pary:',L)
