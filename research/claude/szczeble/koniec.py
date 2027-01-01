#!/usr/bin/env python3
"""Claude, 1.01.2027: zapas liczenia na wierzcholek na wszystkich szczeblach i na n=R-1, gdzie graf juz istnieje."""
import io,contextlib,gzip
with contextlib.redirect_stdout(io.StringIO()): from szczeble import *
m=[10**9,-1]; g=0
for l in gzip.open(D+'r38_27.g6.gz','rt'):
    l=l.strip()
    if l: e=sum(bin(ord(c)-63).count('1') for c in l[1:]); e=min(e,351-e); m=[min(m[0],e),max(m[1],e)]; g+=1
print('(3,8) na 27: grafow',g,'krawedzi od-do',m,'(z literatury wpisane 85)'); E[3,8,27]=tuple(m)
def zapas(s,t,n,p,q):
    w=[]
    for d in range(max(0,n-q),min(n-1,p-1)+1):
        a=zak(s-1,t,d); b=zak(t-1,s,n-1-d)
        if a is None or b is None: return None
        w.append(a[1]+b[1]-((n-1)*(n-2)/2-1.5*d*(n-1-d)))
    return max(w)
for (s,t),x in R.items():
    p,q=r(s-1,t),r(s,t-1); print((s,t),'kara',p+q-x,'| zapas od gory do R-1:',[(n,zapas(s,t,n,p,q)) for n in range(p+q-1,x-2,-1)],'| wzgledny przy R-1:',(lambda z:None if z is None else round(z/((x-2)*(x-3)/2),3))(zapas(s,t,x-1,p,q)))
