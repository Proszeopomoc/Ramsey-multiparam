#!/usr/bin/env python3
import io,contextlib,subprocess,glob,os
with contextlib.redirect_stdout(io.StringIO()): from szczeble import *
for p in glob.glob(D+'mckay/r36_*.g6*'): plik(3,6,p)
m=[85,94]; E[3,8,27]=(85,94)
def tab(s,t):
    o=[]
    for d in range(0,30):
        a=zak(s-1,t,d); b=zak(t-1,s,d)
        if a: o.append(f'A {d} {a[1]}')
        if b: o.append(f'B {d} {b[1]}')
    p=f'/tmp/tab{s}{t}.txt'; open(p,'w').write('\n'.join(o)); return p
def run(s,t,cmd):
    r=subprocess.run(f'{cmd} | /tmp/kap {s} {t} {tab(s,t)}',shell=True,capture_output=True,text=True).stdout.split('\n'); W={}
    for l in r:
        if l: n,d,mm,z,k0,ks,k1,g=l.split(); W.setdefault(int(n),[]).append((int(d),int(mm),float(z),int(k0),float(ks),int(k1),int(g)))
    print(f'\n({s},{t}), R={R.get((s,t))}'); 
    for n in sorted(W): print(f'  n={n} grafow {W[n][0][6]}: '+'; '.join(f'{d}+{mm}: zapas {z:g}, kappa min {a} sr {b:.1f}' for d,mm,z,a,b,c,_ in W[n]),flush=True)
M=D+'mckay/'
run(3,5,f'cat {M}r35_*.g6'); run(3,6,f'(cat {M}r36_*.g6; zcat {M}r36_*.g6.gz)'); run(4,4,f'(cat {M}r44_*.g6; zcat {M}r44_*.g6.gz)'); run(4,5,f'zcat {D}r45_24.g6.gz')
