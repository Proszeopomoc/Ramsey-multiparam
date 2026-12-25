#!/usr/bin/env python3
"""Reguły wielomianowe nad F_43 (wersja bez pysat i numpy, na PC).
  python reguly43_pc.py list                  -> lista reguł (nr nazwa)
  python reguly43_pc.py cnf NR plik.cnf       -> CNF: zmienna v+1 = wartość v jest czerwona
  python reguly43_pc.py verify NR wynik.txt   -> dekoduje model CaDiCaL i NIEZALEŻNIE sprawdza brak jednokolorowej K5
"""
import sys, itertools
p=43
def rules():
    R=[('suma i+j',lambda i,j:i+j)]
    for c in range(1,p): R.append((f'i^2+j^2+{c}ij',lambda i,j,c=c:i*i+j*j+c*i*j))
    for c in range(1,p): R.append((f'(i-j)^2+{c}(i+j)',lambda i,j,c=c:(i-j)**2+c*(i+j)))
    return R
def cnf(nr,path):
    g=rules()[nr][1]
    val={(i,j):g(i,j)%p for i in range(p) for j in range(i+1,p)}
    masks=set()
    for q in itertools.combinations(range(p),5):
        m=0
        for a,b in itertools.combinations(q,2): m|=1<<val[(a,b)]
        masks.add(m)
    with open(path,'w',newline='\n') as f:
        f.write(f'p cnf {p} {2*len(masks)}\n')
        for m in masks:
            c=[v+1 for v in range(p) if m>>v&1]
            f.write(' '.join(str(-x) for x in c)+' 0\n'+' '.join(map(str,c))+' 0\n')
def verify(nr,path):
    lines=open(path).read().split('\n')
    st=[l for l in lines if l.startswith('s ')]
    print('status:',st)
    if not st or 'UNSAT' in st[0] or 'SATISFIABLE' not in st[0]: return
    lits=[int(x) for l in lines if l.startswith('v ') for x in l[2:].split()]
    red={v-1 for v in lits if v>0}
    g=rules()[nr][1]
    col={(i,j):(g(i,j)%p in red) for i in range(p) for j in range(i+1,p)}
    bad=0
    for q in itertools.combinations(range(p),5):
        cs={col[e] for e in itertools.combinations(q,2)}
        if len(cs)==1: bad+=1
    print('czerwone wartości:',sorted(red))
    print('jednokolorowych K5:',bad,'->','KONTRPRZYKŁAD NA R(5,5)=43 (sprawdzić dalej!)' if bad==0 else 'BŁĄD modelu')
if __name__=='__main__':
    a=sys.argv
    if a[1]=='list':
        for k,(n,_) in enumerate(rules()): print(k,n)
    elif a[1]=='cnf': cnf(int(a[2]),a[3])
    elif a[1]=='verify': verify(int(a[2]),a[3])
