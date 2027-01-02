"""Claude, 2.01.2027: n=43 jest pierwsze, wiec zakaz pomnozony przez k=1..21 tez jest zakazem. Najmniejsza liczba RODZIN zakazow, ktora wyklucza wszystkie ciagi."""
from zakazy import *
n=43;Z=zak(n);dl=lambda i:min(i%n,-i%n);rod={}
for z in Z: rod.setdefault(min(tuple(sorted(dl(k*x) for x in z)) for k in range(1,22)),[]).append(z)
B=sorted(rod,key=lambda b:(len(b),b));print('rodzin',len(B),Counter(map(len,B)),'rozmiary',Counter(len(v) for v in rod.values()))
# dokladne minimum: kazdy ciag musi trafic w co najmniej jedna wybrana rodzine (najmniejszy zbior trafiajacy, MaxSAT)
import numpy as np
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF
X=np.arange(1<<20,dtype=np.int64);M=np.zeros(1<<20,dtype=np.int64) # bit 20 (x21)=0 bez straty ogolnosci (zamiana kolorow)
for i,b in enumerate(B):
    h=np.zeros(1<<20,bool)
    for z in rod[b]: m=sum(1<<(x-1) for x in z);w=X&m;h|=(w==0)|(w==m)
    M|=h.astype(np.int64)<<i
print('ciagow bez zadnego zakazu:',int((M==0).sum()))
u=np.unique(M);u=sorted(u.tolist(),key=lambda v:bin(v).count('1'));mi=[]
for v in u:
    if not any(w&v==w for w in mi): mi.append(v)
W=WCNF()
for v in mi: W.append([i+1 for i in range(len(B)) if v>>i&1])
for i in range(len(B)): W.append([-(i+1)],weight=1000+len(B[i]))
S=[B[i-1] for i in RC2(W).compute() if i>0]
print('najmniej rodzin:',len(S),S)
T=[z for b in S for z in rod[b]]
# drzewo z propagacja: ile lisci
import sys;sys.setrecursionlimit(10**5)
def prop(v):
    while True:
        zm=False
        for z in T:
            w=[v.get(x) for x in z];nn=w.count(None)
            if nn==0 and len(set(w))==1:return None
            if nn==1:
                s={y for y in w if y is not None}
                if len(s)==1:x=[x for x in z if x not in v][0];v[x]=not s.pop();zm=True
        if not zm:return v
def lisc(v):
    v=prop(dict(v))
    if v is None:return 1
    naj=None
    for x in range(1,22):
        if x not in v:
            a=prop({**v,x:True});b=prop({**v,x:False});w=(a is None)+(b is None),(21 if a is None else len(a))*(21 if b is None else len(b))
            if naj is None or w>naj[0]:naj=(w,x)
    x=naj[1];return lisc({**v,x:True})+lisc({**v,x:False})
print('zakazow',len(T),'lisci drzewa przy x1=1:',lisc({1:True}))
import json;json.dump([(sorted(z),Z[z]) for z in T],open('/tmp/T43.json','w'))
