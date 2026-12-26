# Czy przypadek kalibracyjny 2:21 (CNF z gen_sym_cnf.py 5 5 42 2 21) NA PEWNO ma rozwiązanie?
# Bierzemy grafy z katalogu z inwolucją bez punktów stałych, przenumerowujemy pary na (2c, 2c+1)
# i sprawdzamy, że wynikające wartości zmiennych orbit spełniają KAŻDĄ klauzulę tego CNF.
import pynauty, itertools, subprocess
L=[l.strip() for l in open('/home/claude/ramsey-multiparam/data/r55_42some.g6') if l.strip()]
def dec(s):
    n=ord(s[0])-63;bits=[]
    for ch in s[1:]:
        v=ord(ch)-63;bits+=[(v>>k)&1 for k in range(5,-1,-1)]
    A=[[0]*n for _ in range(n)];k=0
    for j in range(1,n):
        for i in range(j):A[i][j]=A[j][i]=bits[k];k+=1
    return A
subprocess.run(['python3','/home/claude/ramsey-multiparam/research/claude/symetria-55/gen_sym_cnf.py','5','5','42','2','21','/tmp/k.cnf'],check=True,capture_output=True)
lines=open('/tmp/k.cnf').read().split('\n'); nv=int(lines[0].split()[2])
CL=[list(map(int,l.split()[:-1])) for l in lines[1:] if l.strip()]
n=42
orb={};v=0;sig=[i^1 for i in range(n)]
for i in range(n):
    for j in range(i+1,n):
        if (i,j) in orb: continue
        v+=1;a,b=i,j
        while True:
            orb[(min(a,b),max(a,b))]=v;a,b=sig[a],sig[b]
            if (min(a,b),max(a,b))==(i,j):break
ile=0;ok=0
for s in L:
    A=dec(s);g=pynauty.Graph(n,adjacency_dict={i:[j for j in range(n) if A[i][j]] for i in range(n)})
    gens,grpsize,_,_,_=pynauty.autgrp(g)
    inv=[p for p in gens if all(p[p[i]]==i for i in range(n)) and all(p[i]!=i for i in range(n))]
    if not inv: continue
    ile+=1;s_=inv[0];seen=set();order=[]
    for i in range(n):
        if i not in seen: order+= [i,s_[i]]; seen|={i,s_[i]}
    B=[[A[order[a]][order[b]] for b in range(n)] for a in range(n)]
    if B[0][1]==0: B=[[0 if a==b else 1-B[a][b] for b in range(n)] for a in range(n)]  # klauzula [1]: krawędź 0–1 czerwona
    val={}
    good=True
    for (a,b),o in orb.items():
        x=B[a][b]
        if o in val and val[o]!=x: good=False
        val[o]=x
    lit=lambda l: val[abs(l)]==(1 if l>0 else 0)
    if good and all(any(lit(l) for l in c) for c in CL): ok+=1
print(f'grafów z inwolucją bez punktów stałych: {ile}; spełnia CNF kalibracji: {ok}; klauzul: {len(CL)}')
