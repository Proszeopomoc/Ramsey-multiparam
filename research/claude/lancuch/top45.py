# Dokładny łańcuch (kolor zależy tylko od |i−j|) dla (4,5): czerwonej K4 i niebieskiej K5 brak. CaDiCaL + DRAT.
import itertools, subprocess
for n in [20,21,22,23,24]:
    cl=set()
    for k,sgn in ((4,1),(5,-1)):
        for q in itertools.combinations(range(n),k):
            cl.add((sgn,frozenset(abs(a-b) for a,b in itertools.combinations(q,2))))
    with open('t.cnf','w') as f:
        f.write(f'p cnf {n-1} {len(cl)}\n')
        for sgn,c in cl: f.write(' '.join(str(-sgn*x) for x in c)+' 0\n')
    r=subprocess.run(['/tmp/cadical/build/cadical','-q','t.cnf','t.drat'],capture_output=True,text=True).stdout
    st=[l for l in r.split('\n') if l.startswith('s ')][0]; v=''
    if 'UNSAT' in st:
        v=[l for l in subprocess.run(['/tmp/drat-trim/drat-trim','t.cnf','t.drat'],capture_output=True,text=True).stdout.replace('\r','\n').split('\n') if l.startswith('s ')][0]
    print(n,st,v,flush=True)
