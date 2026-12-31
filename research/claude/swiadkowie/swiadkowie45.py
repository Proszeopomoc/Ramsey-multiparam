# (4,5,24): v stopnia 13 => A = czerwone sasiedztwo (pelny (3,5,13)), B = 10 niebieskich.
# Swiadek twardosci krawedzi vx (x in B): czerwona krawedz {a,b} w A z x czerwonym do a i b.
import gzip,collections,itertools
def g6(line):
    b=[c-63 for c in line.strip().encode()]; n=b[0]; bits=[]
    for x in b[1:]:
        for i in range(5,-1,-1): bits.append((x>>i)&1)
    adj=[0]*n; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: adj[i]|=1<<j; adj[j]|=1<<i
            k+=1
    return n,adj
ile=collections.Counter(); poj=collections.Counter(); minsw=collections.Counter(); par=collections.Counter(); N=0
with gzip.open('data/r45_24.g6.gz','rt') as f:
    for line in f:
        n,adj=g6(line); d=[bin(a).count('1') for a in adj]
        if 13 not in d: continue
        N+=1
        for v in range(n):
            if d[v]!=13: continue
            A=[a for a in range(n) if adj[v]>>a&1]; B=[x for x in range(n) if x!=v and not adj[v]>>x&1]
            E=[(a,b) for a,b in itertools.combinations(A,2) if adj[a]>>b&1]
            sw={x:[e for e in E if adj[x]>>e[0]&1 and adj[x]>>e[1]&1] for x in B}
            minsw[min(len(s) for s in sw.values())]+=1
            for e in E: poj[sum(1 for x in B if e in sw[x])]+=1
            ile[len(B)]+=1
            for x,y in itertools.combinations(B,2):
                wsp=len(set(sw[x])&set(sw[y])); par[(wsp>0, bool(adj[x]>>y&1))]+=1
print('grafow ze stopniem 13:',N,' wierzcholkow v:',sum(ile.values()),' |B|:',dict(ile))
print('najmniej swiadkow na x (rozklad):',dict(sorted(minsw.items())))
print('pojemnosc uzyta P(e) (rozklad po czerwonych krawedziach A):',dict(sorted(poj.items())))
print('pary w B: (maja wspolnego swiadka, krawedz czerwona) ->',dict(par))
