#!/usr/bin/env python3
"""Claude, 1.01.2027: jak maly moze byc certyfikat i czy certyfikaty roznych grafow z 656 podobnie duze; pokrycie w tej samej numeracji katalogu."""
import random,time,statistics as st
from itertools import combinations
from graf42 import K2,klik,dop,unsat
def cert(R,B,rng,bl=24):
    E=list(combinations(range(42),2)); rng.shuffle(E); kr={c:set(combinations(sorted(c),2)) for c in R+B}; r,b=R,B
    s0=[E[i:i+bl] for i in range(0,861,bl)]
    while s0:
        ch=s0.pop(); s=set(ch); r2=[c for c in r if not kr[c]&s]; b2=[c for c in b if not kr[c]&s]
        if unsat(r2,b2): r,b=r2,b2
        elif len(ch)>1: s0+=[ch[:len(ch)//2],ch[len(ch)//2:]]
    return r,b,{e for c in r+b for e in kr[c]}
rng=random.Random(8); T=time.time(); w=[]
a=K2[0]; R,B=klik(a,42,4),klik(dop(a),42,4)
while time.time()-T<150: w.append(len(cert(R,B,rng)[2]))
print('graf 1:',len(w),'prob, krawedzi min/srednio/max',min(w),round(st.mean(w)),max(w))
T=time.time(); rozm=[]; licz=0; zg=0
for i in rng.sample(range(656),60):
    a=K2[i]; R,B=klik(a,42,4),klik(dop(a),42,4); assert unsat(R,B); r,b,u=cert(R,B,rng); rozm.append(len(u)); licz+=1
    for j in range(656):
        if j!=i and all((K2[j][x]>>y&1)==(a[x]>>y&1) for x,y in u): zg+=1
    if time.time()-T>200: break
print('probka',licz,'grafow z 656: min/srednio/max',min(rozm),round(st.mean(rozm)),max(rozm),'| inne grafy katalogu zawierajace certyfikat w tej samej numeracji:',zg)
print('wszystkie 656 nierozszerzalne:',all(unsat(klik(a,42,4),klik(dop(a),42,4)) for a in K2))
