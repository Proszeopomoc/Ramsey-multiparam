#!/usr/bin/env python3
"""Claude, 1.01.2027: (4,5) na 27 i 26 wierzcholkach. Suma (f-g) po wierzcholkach = 0, wiec istnieje v z f-g >= 0, czyli e_cz(A)+e_nb(B) >= g(d).
Zostaja tylko pary (A,B) z prawie najwieksza liczba krawedzi; sprawdzamy je wszystkie SAT-em."""
import io,contextlib,time,sys,multiprocessing as mp
with contextlib.redirect_stdout(io.StringIO()): from klej import *
ec=lambda G:sum(map(sum,G[1]))//2
def pary(n):
    o=[]
    for d in range(n-18,14):
        m=n-1-d; g=(n-1)*(n-2)/2-1.5*d*m; AA=[(ec(A),A) for A in A35(d)]; mx=max(e for e,_ in AA); BB=[]
        for l in (open(D+f'r44_{m}.g6') if m>14 else gzip.open(D+f'r44_{m}.g6.gz','rt')):
            l=l.strip()
            if not l: continue
            e=m*(m-1)//2-sum(bin(ord(c)-63).count('1') for c in l[1:])
            if e+mx>=g: BB.append((e,l))
        p=[(d,i,l) for i,(x,_) in enumerate(AA) for e,l in BB if x+e>=g]; print(f'n={n} stopien {d}+{m}: prog {g}, grafow B {len(BB)}, par do sklejenia {len(p)}',flush=True); o+=p
    return o
AC={}
def praca(x):
    d,i,l=x
    if d not in AC: AC[d]=A35(d)
    return x,unsat(AC[d][i],g6(l))
if __name__=='__main__':
    n=int(sys.argv[1]); P=pary(n); czesc,ile=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>3 else (0,1); P=P[czesc::ile]; lim=float(sys.argv[2]); t=time.time(); w=Counter()
    with mp.Pool() as p:
        for x,u in p.imap_unordered(praca,P,chunksize=2):
            w[u]+=1
            if not u: print('SKLEJA SIE!',x,flush=True)
            if time.time()-t>lim: print('LIMIT CZASU',dict(w),'z',len(P),flush=True); p.terminate(); sys.exit()
    print(f'n={n}: sprawdzono wszystkie {sum(w.values())} z {len(P)}; nie skleja sie {w[True]}, skleja sie {w[False]}; {time.time()-t:.0f} s',flush=True)
