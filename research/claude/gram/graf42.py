#!/usr/bin/env python3
"""Claude, 1.01.2027: niezalezne sprawdzenie grafu [5-5-42-1] z raportu GPT + wlasny certyfikat czesciowy (SAT, CaDiCaL)."""
import sys,random,time
from itertools import combinations
from pysat.solvers import Solver
def g6(l):
    b=[ord(c)-63 for c in l.strip()]; n=b[0]; bits=[(x>>(5-i))&1 for x in b[1:] for i in range(6)]; a=[0]*n; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: a[i]|=1<<j; a[j]|=1<<i
            k+=1
    return a
def klik(a,n,k):
    o=[]
    def go(c,cand):
        if len(c)==k: o.append(tuple(c)); return
        while cand:
            v=cand.bit_length()-1; cand^=1<<v; go(c+[v],cand&a[v])
    go([],(1<<n)-1); return o
full=(1<<42)-1
def dop(a): return [full&~a[i]&~(1<<i) for i in range(42)]
K=[g6(l) for l in open('../../../data/r55_42some.g6') if l.strip()]; K2=[]
for a in K: K2+= [a,dop(a)]
print('grafow z dopelnieniami',len(K2))
def unsat(R,B): # x_v=1: krawedz v-nowy czerwona
    with Solver('cadical153',bootstrap_with=[[-(v+1) for v in c] for c in R]+[[v+1 for v in c] for c in B]) as s: return not s.solve()
if __name__=='__main__':
    traf=[]
    for i,a in enumerate(K2):
        if sum(bin(x).count('1') for x in a)//2==425:
            r,b=klik(a,42,4),klik(dop(a),42,4)
            if (len(r),len(b))==(1141,1172): traf.append(i)
    print('425 czerwonych, 1141/1172 czworek: grafow pasujacych',len(traf),traf)
    a=K2[traf[0]]; R,B=klik(a,42,4),klik(dop(a),42,4); print('piatki czerw/nieb',len(klik(a,42,5)),len(klik(dop(a),42,5)))
    t=time.time(); print('brak rozszerzenia (UNSAT):',unsat(R,B),round(time.time()-t,2),'s')
    open('/tmp/H42.txt','w').write('\n'.join(' '.join(map(str,c)) for c in [(len(R),len(B))]+R+B))
    best=None; T0=time.time(); random.seed(3)
    for proba in range(6):
        E=[frozenset(e) for e in combinations(range(42),2)]; random.shuffle(E); r,b=R,B; out=set()
        kr={c:[frozenset(e) for e in combinations(c,2)] for c in R+B}
        st=[E[i:i+24] for i in range(0,len(E),24)]
        while st:
            ch=st.pop(); s=set(ch); r2=[c for c in r if not any(e in s for e in kr[c])]; b2=[c for c in b if not any(e in s for e in kr[c])]
            if unsat(r2,b2): r,b=r2,b2; out|=s
            elif len(ch)>1: st+= [ch[:len(ch)//2],ch[len(ch)//2:]]
            if time.time()-T0>400: break
        else:
            uz={e for c in r+b for e in kr[c]}; print('certyfikat: ustalonych krawedzi',len(uz),'dowolnych',861-len(uz),'czworek',len(r),len(b),round(time.time()-T0),'s',flush=True)
            if best is None or len(uz)<best[0]: best=(len(uz),r,b)
            continue
        break
    if best:
        n,r,b=best; assert unsat(r,b); assert all(a[x]>>y&1 for c in r for x,y in combinations(c,2)) and not any(a[x]>>y&1 for c in b for x,y in combinations(c,2))
        M=[['?']*42 for _ in range(42)]
        for c,z in [(c,'1') for c in r]+[(c,'0') for c in b]:
            for x,y in combinations(c,2): M[x][y]=M[y][x]=z
        open('certyfikat_42.txt','w').write('\n'.join(''.join(x) for x in M)+'\n'); print('najmniejszy',n,'zapisany, sprawdzony')
