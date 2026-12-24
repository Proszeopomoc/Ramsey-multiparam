from itertools import combinations
from collections import defaultdict
import json

def canon(p):
    d={}
    return tuple(d.setdefault(x,len(d)) for x in p)

def run(n,k=3):
    edges=list(combinations(range(n),2))
    idx={e:i for i,e in enumerate(edges)}
    H=[tuple(idx[e] for e in combinations(s,2)) for s in combinations(range(n),k)]
    D={tuple(range(len(edges))):1}
    ops=0
    peak=1
    for h in H:
        E=D.copy()
        for p,w in D.items():
            ops+=1
            labels={p[i] for i in h}
            key=canon(p[h[0]] if x in labels else x for x in p)
            E[key]=E.get(key,0)-w
            if not E[key]: del E[key]
        D=E
        peak=max(peak,len(D))
    swaps=[]
    for i in range(n-1):
        def f(x): return i+1 if x==i else i if x==i+1 else x
        swaps.append([idx[tuple(sorted((f(a),f(b))))] for a,b in edges])
    unseen=set(D)
    coeff=[0]*(len(edges)+1)
    orbits=0
    while unseen:
        p=unseen.pop()
        queue=[p]
        for x in queue:
            for s in swaps:
                y=canon(x[i] for i in s)
                assert D[y]==D[p]
                if y in unseen:
                    unseen.remove(y)
                    queue.append(y)
        orbits+=1
        coeff[len(set(p))]+=len(queue)*D[p]
    direct=[0]*len(coeff)
    for p,w in D.items(): direct[len(set(p))]+=w
    assert direct==coeff
    return dict(n=n,k=k,subfamilies=2**len(H),ops=ops,peak=peak,states=len(D),orbits=orbits,coeff=coeff,value=sum(w*2**i for i,w in enumerate(coeff)))

if __name__=='__main__':
    print(json.dumps([run(n) for n in range(3,7)],indent=2))
