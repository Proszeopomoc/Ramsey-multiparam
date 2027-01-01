#!/usr/bin/env python3
"""Claude, 1.01.2027: wspolne wzorce blokujace 43. wierzcholek dla wielu z 656 grafow (pomysl certyfikatu: GPT na podstawie przemyslen M. Machury i wynikow tej pracy).
Dla kazdej z 6 rodzin (zarodek + miekkie krawedzie) wzorzec = zarodek bez miekkich krawedzi. Potem laczenie rodzin przez wspolne K41."""
import random,json,time,sys
from itertools import combinations
import pynauty
from g42 import K,K2,klik,dop,unsat
N=42
def kan(a): return pynauty.certificate(pynauty.Graph(N,adjacency_dict={i:[j for j in range(N) if a[i]>>j&1] for i in range(N)}))
def kl2(a): return min(kan(a),kan(dop(a)))
def flip(a,E):
    a=a[:]
    for x,y in E: a[x]^=1<<y; a[y]^=1<<x
    return a
def dobry_po(a,x,y): # krawedz x,y w a: czy jej kolor nie lezy w piatce
    c=a if a[x]>>y&1 else dop(a); w=c[x]&c[y]
    v=[i for i in range(N) if w>>i&1]
    return not any(c[p]>>q&1 and c[p]>>r&1 and c[q]>>r&1 for p,q,r in combinations(v,3))
def miekkie(a): return [(x,y) for x,y in combinations(range(N),2) if dobry_po(flip(a,[(x,y)]),x,y)]
ind={kl2(a):i for i,a in enumerate(K)}; assert len(ind)==328
S=[miekkie(a) for a in K]
par=list(range(328))
def f(x):
    while par[x]!=x: x=par[x]
    return x
for i,a in enumerate(K):
    for e in S[i]: par[f(i)]=f(ind[kl2(flip(a,[e]))])
sk={}
for i in range(328): sk.setdefault(f(i),[]).append(i)
print('rodziny',sorted(map(len,sk.values()),reverse=True))
def dobry(a): return not klik(a,N,5) and not klik(dop(a),N,5)
def kostka(i):
    # przez kolejne dobre zmiany w obrebie miekkich krawedzi zarodka
    o={}; 
    for m in range(1<<len(S[i])):
        E=[e for k,e in enumerate(S[i]) if m>>k&1]; b=flip(K[i],E)
        if dobry(b): o[m]=ind[kl2(b)]
    return o
Z=[]
for c in sorted(sk.values(),key=len,reverse=True):
    for i in sorted(c,key=lambda i:-len(S[i]))[:12]:
        o=kostka(i)
        if set(o.values())==set(c): break
    else: print('brak zarodka w',len(c)); continue
    Z.append((i,c,o))
kr=lambda c:set(combinations(sorted(c),2))
def czworki(a,wolne): 
    w=set(wolne); return [c for c in klik(a,N,4) if not kr(c)&w],[c for c in klik(dop(a),N,4) if not kr(c)&w]
def zmniejsz(R,B,rng,bl=24):
    E=list(combinations(range(N),2)); rng.shuffle(E); r,b=R,B; s0=[E[i:i+bl] for i in range(0,861,bl)]
    while s0:
        ch=s0.pop(); s=set(ch); r2=[c for c in r if not kr(c)&s]; b2=[c for c in b if not kr(c)&s]
        if unsat(r2,b2): r,b=r2,b2
        elif len(ch)>1: s0+=[ch[:len(ch)//2],ch[len(ch)//2:]]
    return r,b,{e for c in r+b for e in kr(c)}
if __name__=='__main__':
    rng=random.Random(4); wyn=[]
    for i,c,o in Z:
        R,B=czworki(K[i],S[i]); u=unsat(R,B); best=None
        if u:
            for _ in range(8):
                r,b,E=zmniejsz(R,B,rng)
                if best is None or len(E)<len(best[2]): best=(r,b,E)
            # kontrola: kazdy graf kostki zawiera wzorzec
            assert all(all((flip(K[i],[e for k,e in enumerate(S[i]) if m>>k&1])[x]>>y&1)==(K[i][x]>>y&1) for x,y in best[2]) for m in o)
        print(f'rodzina {len(c)}: zarodek {i}, miekkich {len(S[i])}, czworek bez nich {len(R)}+{len(B)}, WSPOLNY WZORZEC {"TAK" if u else "NIE"}',f'najmniejszy {len(best[2])} krawedzi' if u else '',flush=True)
        if u: wyn.append(dict(zarodek=i,klasy=c,czerwone=best[0],niebieskie=best[1]))
    json.dump(wyn,open('wzorce_rodzin.json','w'))
    print('objete klasy',len({x for w in wyn for x in w['klasy']}),'z 328, czyli z zamiana kolorow',2*len({x for w in wyn for x in w['klasy']}),'z 656')
