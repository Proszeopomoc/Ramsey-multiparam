"""Eksperyment GPT Astra 6.2. Python 3.10+.
Uruchom bez argumentów dla usunięć 0,2,9,20 lub z --consecutive dla 37,38,39,40.
Pomiary na DESKTOP-688UDEC, rzędy 37..42, etykiety ustalone:
0,2,9,20: 1,8,24,36,24,0 (2.736 s)
37,38,39,40: 1,6,30,48,24,0 (2.672 s)
Obie enumeracje dotyczą wyłącznie rozszerzeń wskazanego rdzenia.
"""
import itertools as I, time, functools, json
from pathlib import Path
t=time.perf_counter()
N=37
F=(1<<N)-1
S={2,3,4,6,7,9,10,11,15,16}
def colour(i,j):return int(min((i-j)%41,(j-i)%41) in S)
def mono(q):return len({colour(i,j) for i,j in I.combinations(q,2)})==1
assert not any(mono(q) for q in I.combinations(range(41),5))
original_colour = colour
import sys
removed = {37,38,39,40} if "--consecutive" in sys.argv else {0,2,9,20}
keep = [i for i in range(41) if i not in removed]
def colour(i,j):return original_colour(keep[i],keep[j])
adj=[[0]*N for _ in range(2)]
for i,j in I.combinations(range(N),2):
 c=colour(i,j);adj[c][i]|=1<<j;adj[c][j]|=1<<i
cs=[(sum(1<<i for i in q),colour(*q[:2])) for q in I.combinations(range(N),4) if mono(q)]
profiles=[]
def enum(r,b):
 while True:
  u=[0,0];short=5;p=0
  for m,c in cs:
   if m&(b if c else r):continue
   a=m&~(r|b);k=a.bit_count()
   if not k:return
   if k==1:u[1-c]|=a
   if k<short:short=k;p=a&-a
  if u[0]&u[1]:return
  if not any(u):break
  r|=u[1];b|=u[0]
 if not p:p=F&~(r|b);p=p&-p
 if not p:profiles.append(r);return
 enum(r|p,b);enum(r,b|p)
enum(0,0)
@functools.lru_cache(None)
def clique(mask,c,k):
 if not k:return True
 while mask.bit_count()>=k:
  v=mask&-mask;mask^=v
  if clique(mask&adj[c][v.bit_length()-1],c,k-1):return True
 return False
counts=[0]*6
def extend(groups,k):
 counts[k]+=1
 if k==5:return
 for x in profiles:
  for pat in range(1<<k):
   new=[(1<<k,x,1),(1<<k,F^x,0)]
   for subset,common,c in groups:
    if subset & ~(pat if c else ~pat):continue
    vertices=common&(x if c else F^x);size=subset.bit_count()+1
    if clique(vertices,c,5-size):break
    new.append((subset|(1<<k),vertices,c))
   else:extend(groups+new,k+1)
extend([],0)
print(json.dumps(dict(order=list(range(37,43)),labelled=counts,elapsed_seconds=round(time.perf_counter()-t,3))))
