#!/usr/bin/env python3
"""Claude, 1.01.2027: kontrola w rodzinach rozwiazanych: czy pelne komorki (2,t) i (s,2) blokuja rozszerzenie na n = R-1 i jak jest na n = R-2."""
import glob,os,sys,random,gzip
from itertools import combinations
from pysat.solvers import Solver
R={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25}
def g6(l):
    b=[ord(c)-63 for c in l.strip()]; n=b[0]; bits=[(x>>(5-i))&1 for x in b[1:] for i in range(6)]; a=[0]*n; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: a[i]|=1<<j; a[j]|=1<<i
            k+=1
    return a,n
def kliki(a,n,k):
    o=[]
    def go(c,cand,wsp):
        if len(c)==k: o.append((tuple(c),wsp)); return
        while cand:
            v=cand.bit_length()-1; cand^=1<<v; go(c+[v],cand&a[v],wsp&a[v])
    go([],(1<<n)-1,(1<<n)-1); return o
def badaj(plik,s,t,maxg=300):
    L=[l for l in (gzip.open(plik,'rt') if plik.endswith('.gz') else open(plik)) if l.strip()]; random.Random(1).shuffle(L); L=L[:maxg]; w=[0,0,0,0]
    for l in L:
        a,n=g6(l); d=[((1<<n)-1)&~a[i]&~(1<<i) for i in range(n)]
        if kliki(a,n,s): a,d=d,a
        if kliki(a,n,s) or kliki(d,n,t): return None
        kr,kb=kliki(a,n,s-1),kliki(d,n,t-1)
        pr=[c for c,W in kliki(a,n,s-2) if bin(W).count('1')==t-1]; pb=[c for c,W in kliki(d,n,t-2) if bin(W).count('1')==s-1]
        def un(r,b):
            with Solver('cadical153',bootstrap_with=[[-(v+1) for v in c] for c in r]+[[v+1 for v in c] for c in b]) as q: return not q.solve()
        w[0]+=1; w[1]+=un([c for c,_ in kr],[c for c,_ in kb]); w[2]+=un(pr,pb); w[3]+=len(pr)+len(pb)
    return n,w
if __name__!="__main__": glob.glob=lambda *a,**k:[]
pl=[(3,4,'mckay/r34_8.g6'),(3,4,'mckay/r34_7.g6'),(3,5,'mckay/r35_13.g6'),(3,5,'mckay/r35_12.g6'),(3,6,'r36_17.g6'),(3,7,'r37_22.g6'),(3,9,'r39_35.g6'),(3,8,'r38_27.g6.gz'),(4,4,'r44_17.g6'),(4,4,'r44_16.g6')]
for f in sorted(glob.glob('../../../data/**/*r45_24*',recursive=True)): pl.append((4,5,os.path.relpath(f,'../../../data')))
pl.append((5,5,'r55_42some.g6'))
print('rodzina | n | R-1 | grafow | nierozszerzalnych | zablokowanych samymi pelnymi komorkami (2,t),(s,2) | pelnych komorek na graf')
for s,t,f in (pl if __name__=="__main__" else []):
    p='../../../data/'+f
    if not os.path.exists(p): print(s,t,f,'brak pliku'); continue
    r=badaj(p,s,t)
    if r: n,w=r; print(f'({s},{t}) | {n} | {R.get((s,t),43)-1} | {w[0]} | {w[1]} | {w[2]} | {w[3]/w[0]:.1f}',flush=True)
