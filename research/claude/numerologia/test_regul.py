#!/usr/bin/env python3
"""Uczciwy test: czy reguła (wzór w s,t) dopasowana tylko do przekątnej
R(2,2)=2, R(3,3)=6, R(4,4)=18 przewiduje znane wartości nieprzekątne?
Gramatyka (ustalona PRZED zobaczeniem testu): liście s, t, 1, 2;
działania + − × ÷, silnia (argument całkowity 0..12), pierwiastek (gdy wymierny).
Wyrażenia wyliczane po rozmiarze (liczba węzłów), duplikaty usuwane po wektorze wartości.
"""
from fractions import Fraction as F
from math import factorial, isqrt
import sys, itertools, collections
TRAIN=[(2,2),(3,3),(4,4)]; YT=[2,6,18]
TEST=[(3,6),(3,7),(3,8),(3,9),(4,5)]; YS=[18,23,28,36,25]
EXTRA=[(5,5)]  # 43..46
P=TRAIN+TEST+EXTRA; NP=len(P)
LIM=F(10**7)
def ok(v): return v is not None and abs(v)<=LIM
def un(vec):
    out=[]
    # silnia
    if all(x.denominator==1 and 0<=x<=12 for x in vec): out.append(('!',tuple(F(factorial(int(x))) for x in vec)))
    r=[]
    for x in vec:
        if x<0: break
        a,b=x.numerator,x.denominator; sa,sb=isqrt(a),isqrt(b)
        if sa*sa!=a or sb*sb!=b: break
        r.append(F(sa,sb))
    else: out.append(('√',tuple(r)))
    return out
def bi(a,b):
    yield '+',tuple(x+y for x,y in zip(a,b))
    yield '-',tuple(x-y for x,y in zip(a,b))
    yield '*',tuple(x*y for x,y in zip(a,b))
    if all(y!=0 for y in b): yield '/',tuple(x/y for x,y in zip(a,b))
K=int(sys.argv[1]) if len(sys.argv)>1 else 9
seen={}; bysize=collections.defaultdict(dict)
def add(sz,vec,expr):
    if not all(ok(x) for x in vec) or vec in seen: return
    seen[vec]=expr; bysize[sz][vec]=expr
add(1,tuple(F(s) for s,t in P),'s'); add(1,tuple(F(t) for s,t in P),'t')
add(1,tuple(F(1) for _ in P),'1'); add(1,tuple(F(2) for _ in P),'2')
for sz in range(2,K+1):
    for vec,e in list(bysize[sz-1].items()):
        for op,v in un(vec):
            if v!=vec: add(sz,v,f'{op}({e})' if op=='√' else f'({e})!')
    for a in range(1,sz-1):
        b=sz-1-a
        for va,ea in list(bysize[a].items()):
            for vb,eb in list(bysize[b].items()):
                for op,v in bi(va,vb): add(sz,v,f'({ea}{op}{eb})')
    print(f'rozmiar {sz}: {len(bysize[sz])} nowych, razem {len(seen)}',file=sys.stderr)
def fit(target):
    return [(v,e) for v,e in seen.items() if [v[i] for i in range(3)]==[F(x) for x in target]]
fits=fit(YT)
print(f'Wszystkich różnych reguł (rozmiar ≤{K}): {len(seen)}')
print(f'Reguł zgodnych z przekątną 2,6,18: {len(fits)}')
hits=collections.Counter(); pelne=[]
pred=collections.defaultdict(collections.Counter)
for v,e in fits:
    h=sum(v[3+i]==YS[i] for i in range(5)); hits[h]+=1
    for i in range(5): pred[TEST[i]][v[3+i]]+=1
    if h==5: pelne.append(e)
print('Ile z 5 wartości testowych trafia reguła -> liczba reguł:',dict(sorted(hits.items())))
for i,(st) in enumerate(TEST):
    c=pred[st]; top=c.most_common(4)
    print(f'R{st} prawdziwe {YS[i]}: trafia {c[F(YS[i])]} z {len(fits)} reguł; najczęstsze przewidywania {[(str(k),n) for k,n in top]}')
p55=collections.Counter(v[8] for v,e in fits)
print('Przewidywania R(5,5) w przedziale 43..46:',sum(n for k,n in p55.items() if 43<=k<=46),'z',len(fits))
print('Reguły trafiające wszystkie 5:',pelne[:10])
for v,e in fits[:8]: print('  przykład:',e,'->',[str(x) for x in v[3:]])
# kontrola: inne „przekątne” w pobliżu — czy równie łatwo dopasować?
print('\nKONTROLA (zmyślone przekątne):')
for alt in [(2,6,17),(2,6,19),(2,7,18),(3,6,18),(2,5,18),(2,6,20)]:
    print(f'  {alt}: {len(fit(alt))} zgodnych reguł')
