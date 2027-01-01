#!/usr/bin/env python3
"""Claude, 1.01.2027 (pytanie M. Machury: czy da sie wyprowadzic ogolna regule kar?). Co wynika z twierdzen i jak kara dzieli sie w grafach krytycznych."""
import gzip
R={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25}
r=lambda a,b:(max(a,b) if min(a,b)==2 else R[min(a,b),max(a,b)])
print('pole | kara | z twierdzen: od (parzystosc) do (Burr-Erdos-Faudree-Schelp) ')
for (s,t),n in R.items():
    p,q=r(s-1,t),r(s,t-1); lo=int(p%2==0 and q%2==0); hi=min(p-(2*s-3),q-(2*t-3)); c=p+q-n; assert lo<=c<=hi; print(f'({s},{t}) | {c} | {lo}..{hi}','| WYPROWADZONA DOKLADNIE' if lo==hi else '')
p=q=25; print('(5,5) | 4..7 | 0 ..',min(p-7,q-7))
D='../../../data/'
F={(3,4):'mckay/r34_8.g6',(3,5):'mckay/r35_13.g6',(3,6):'r36_17.g6',(3,7):'r37_22.g6',(3,8):'r38_27.g6.gz',(3,9):'r39_35.g6',(4,4):'r44_17.g6',(4,5):'r45_24.g6.gz',(5,5):'r55_42some.g6'}
def stopnie(l):
    b=[ord(c)-63 for c in l.strip()]; n=b[0]; B=[(x>>(5-i))&1 for x in b[1:] for i in range(6)]; d=[0]*n; k=0
    for j in range(1,n):
        for i in range(j):
            if B[k]: d[i]+=1; d[j]+=1
            k+=1
    return n,d
print('\npole | kara | grafow | sredni luz czerwony + sredni luz niebieski = kara | czesc czerwona | czerwony luz od-do w wierzcholku')
for (s,t),f in F.items():
    o=gzip.open(D+f,'rt') if f.endswith('gz') else open(D+f); a=(r(s-1,t) if (s,t)!=(5,5) else 25)-1; b=(r(s,t-1) if (s,t)!=(5,5) else 25)-1; S=w=g=0; m,M=99,-9
    for l in o:
        if not l.strip(): continue
        n,d=stopnie(l)
        if max(d)>a or n-1-min(d)>b: d=[n-1-x for x in d]
        g+=1; e=[a-x for x in d]; S+=sum(e); w+=n; m=min(m,min(e)); M=max(M,max(e))
        if g>=40000: break
    c=a+b+2-(n+1); x=S/w; print(f'({s},{t}) | {c} | {g} | {x:.3f} + {c-x:.3f} | {x/c if c else 0:.2f} | {m}..{M}')
