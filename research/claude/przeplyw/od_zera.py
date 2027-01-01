#!/usr/bin/env python3
"""Claude, 1.01.2027: R(3,7) <= 23 calkowicie od zera (bez katalogow): buduje rodziny (3,2)..(3,6), liczy klasy (nauty) i probuje skleic 23 wierzcholki."""
import subprocess,pynauty,time
R={2:3,3:6,4:9,5:14,6:18}; F={}; T=time.time()
def kan(a): n=len(a); return pynauty.certificate(pynauty.Graph(n,adjacency_dict={i:[j for j in range(n) if a[i]>>j&1] for i in range(n)}))
def rodz(k,n):
    if (k,n) in F: return F[k,n]
    if n==0: r=[[]]
    elif k==2: r=[[0]] if n==1 else [[2,1]] if n==2 else []
    else:
        o={}
        for d in range(0,min(k-1,n-1)+1):
            H=rodz(k-1,n-1-d)
            if not H: continue
            p=subprocess.run(['/tmp/oz',str(k),str(n),str(d)],input='\n'.join(' '.join('%x'%x for x in h) for h in H)+'\n',capture_output=True,text=True)
            vis=set()
            for l in p.stdout.split('\n'):
                if l and l not in vis:
                    vis.add(l); a=[int(x,16) for x in l.split()]; o.setdefault(kan(a),a)
        r=list(o.values())
    F[k,n]=r; return r
for k,ns in ((3,range(1,7)),(4,range(1,10)),(5,range(9,15))): print(f'(3,{k}):',{n:len(rodz(k,n)) for n in ns},flush=True)
for n in (16,17,18): print(f'(3,6) na {n}: klas',len(rodz(6,n)),round(time.time()-T),'s',flush=True)
for n,d in ((22,4),(22,5),(23,5),(23,6)):
    H=rodz(6,n-1-d); p=subprocess.run(['/tmp/oz','7',str(n),str(d),'t'],input='\n'.join(' '.join('%x'%x for x in h) for h in H)+'\n',capture_output=True,text=True); print(p.stderr.strip(),round(time.time()-T),'s',flush=True)
