#!/usr/bin/env python3
"""Claude, 1.01.2027: most.py + prawo parametryczne (Radziszowski-Kreher): dla grafu bez trójkąta i bez zbioru
niezależnego k+1:  e >= max(0, n-k, 3n-5k, 5n-10k, 6n-13k).  Najpierw kontrola prawa na katalogach z repo, potem most."""
import glob, gzip, re, os
import most
def prawo(k,n): return max(0, n-k, 3*n-5*k, 5*n-10*k, 6*n-13*k)
D = '../../../data/'
print("kontrola prawa na katalogach (min e w katalogu / prawo):")
for f in sorted(set(glob.glob(D+'mckay/r3*.g6')+glob.glob(D+'r3*.g6')+glob.glob(D+'r3*.g6.gz'))):
    g = re.search(r'r3(\d)_(\d+)\.g6', f)
    if not g: continue
    k, n = int(g[1])-1, int(g[2]); mn = None; il = 0
    with (gzip.open(f,'rt') if f.endswith('gz') else open(f)) as h:
        for l in h:
            l = l.strip()
            if not l: continue
            assert ord(l[0])-63 == n
            e = sum(bin(ord(c)-63).count('1') for c in l[1:]); il += 1
            mn = e if mn is None else min(mn,e)
    print(f"  (3,{k+1},{n}): grafów {il}, min e = {mn}, prawo >= {prawo(k,n)}", "OK" if mn >= prawo(k,n) else "ZŁAMANE")
baza = most.prz.__wrapped__
from functools import lru_cache
@lru_cache(None)
def prz2(s,t,n,tryb,toz):
    r = baza(s,t,n,tryb,toz)
    if r is None or n == 0: return r
    lo, hi = r
    if s == 3: lo = max(lo, prawo(t-1,n))
    if t == 3: hi = min(hi, n*(n-1)//2 - prawo(s-1,n))
    return (lo,hi) if lo <= hi else None
most.prz = prz2
print("(s,t)  prawda  most czysty+prawo  most(znane mniejsze)+prawo")
for s,t in [(3,4),(3,5),(3,6),(3,7),(3,8),(3,9),(4,4),(4,5),(5,5)]:
    o = []
    for tryb in ('czysty','znane'):
        z = most.ZNANE.pop((s,t),None); prz2.cache_clear(); o.append(most.gora(s,t,tryb,True))
        if z: most.ZNANE[(s,t)] = z
    print((s,t), most.znana(s,t) or '43-46', *o, flush=True)
