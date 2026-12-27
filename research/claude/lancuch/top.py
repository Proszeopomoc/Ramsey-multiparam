# Cyrkulanty (5,5): punkty w równych odstępach na okręgu, kolor zależy tylko od odległości d = 1..n/2.
# Dla każdego n budujemy CNF (zmienna d = „odległość d czerwona”) i rozwiązujemy CaDiCaL z dowodem DRAT.
import itertools, sys, subprocess
def cnf(n,path):
    dist=lambda a,b:abs(a-b)
    cl=set()
    for c in itertools.combinations(range(n),5):
        pass
        cl.add(frozenset(dist(a,b) for a,b in itertools.combinations(c,2)))
    m=n-1
    with open(path,'w') as f:
        f.write(f'p cnf {m} {2*len(cl)}\n')
        for c in cl:
            f.write(' '.join(str(-x) for x in c)+' 0\n'+' '.join(map(str,c))+' 0\n')
for n in [41,42,43,44]:
    p=f'c{n}.cnf';cnf(n,p)
    r=subprocess.run(['/tmp/cadical/build/cadical','-q',p,f'c{n}.drat'],capture_output=True,text=True).stdout
    st=[l for l in r.split('\n') if l.startswith('s ')][0]
    ver=''
    if 'UNSAT' in st:
        v=subprocess.run(['/tmp/drat-trim/drat-trim',p,f'c{n}.drat'],capture_output=True,text=True).stdout.replace('\r','')
        ver=[l for l in v.split('\n') if l.startswith('s ')][0]
    else:
        model=[int(x) for l in r.split('\n') if l.startswith('v ') for x in l[2:].split() if int(x)>0]
        ver='czerwone odległości: '+str(model)
    print(n,st,ver,flush=True)
