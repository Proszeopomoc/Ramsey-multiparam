#!/usr/bin/env python3
"""Claude, 1.01.2027: f(3,t,n) (najmniej czerwonych K3 + niebieskich K_t) wobec wzoru G_t(n):
t-1 rozłącznych, możliwie równych czerwonych klik, między nimi niebiesko: niebieskiej K_t nie ma, czerwonych K3 jest suma C(n_i,3).
G >= f zawsze (to konstrukcja). szuk = górne oszacowanie f (wyżarzanie); ścisłe wartości: workflow fmin."""
import subprocess
from math import comb
from concurrent.futures import ThreadPoolExecutor
def G(t,n): q,r=divmod(n,t-1); return r*comb(q+1,3)+(t-1-r)*comb(q,3)
R={3:6,4:9,5:14,6:18}; K={3:20,4:30,5:29,6:30}
def f(a): t,n=a; return int(subprocess.run(['./szuk','3',str(t),str(n),'11','20'],capture_output=True,text=True).stdout)
for t in (3,4,5,6):
    ns=list(range(2*(t-1)+1,K[t]+1))
    with ThreadPoolExecutor() as ex: F=list(ex.map(f,[(t,n) for n in ns]))
    print(f"(3,{t})  R={R[t]}  n: f/G (G-f)"); print('  '+'  '.join(f"{n}:{a}/{G(t,n)}({G(t,n)-a})" for n,a in zip(ns,F)),flush=True)
