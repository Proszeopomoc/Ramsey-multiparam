import numpy as np, networkx as nx, json, collections
L=[l.strip() for l in open('/home/claude/ramsey-multiparam/data/r55_42some.g6','rb') if l.strip()]
P=[[int(x) for x in l.split('|')[1].split()] for l in open('/tmp/kat/uk328.txt')]
n=42; h=21; D=np.array([[min(abs(a-b),n-abs(a-b)) for b in range(n)] for a in range(n)])
mult=[a for a in range(1,n) if np.gcd(a,n)==1]
def dmap(d,a): x=(a*d)%n; return min(x,n-x)
seeds=[]
for gi,(s,p) in enumerate(zip(L,P)):
    A=nx.to_numpy_array(nx.from_graph6_bytes(s)); M=A[np.ix_(p,p)]
    C={}
    for d in range(1,h+1):
        v=M[D==d]
        if v.min()==v.max(): C[d]=int(v[0])
    if len(C)<6: continue
    # kanonizacja: mnożniki i zamiana kolorów
    best=None
    for a in mult:
        for flip in (0,1):
            key=tuple(sorted((dmap(d,a),c^flip) for d,c in C.items()))
            if best is None or key<best: best=key
    seeds.append((gi+1,len(C),best))
print('grafów z ≥6 czystymi odległościami:',len(seeds))
cnt=collections.Counter(k for _,k,_ in seeds); print('rozmiary zarodków:',dict(sorted(cnt.items())))
uniq=collections.Counter(b for _,_,b in seeds); print('różnych zarodków (kanonicznie):',len(uniq))
freq=collections.Counter(d for _,_,b in seeds for d,_ in b); print('jak często odległość jest czysta (po kanonizacji):',dict(sorted(freq.items())))
red=np.mean([np.mean([c for _,c in b]) for _,_,b in seeds]); print('udział czerwonych wśród czystych: %.2f'%red)
json.dump([dict(graf=g,k=k,zarodek=[list(x) for x in b]) for g,k,b in seeds],open('zarodki42.json','w'))
