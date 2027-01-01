"""Python 3.10+, bez zewnętrznych bibliotek. Jedynymi parametrami są s,t."""
from itertools import combinations
from collections import defaultdict

def cliques(A,k):
    for vv in combinations(range(len(A)),k):
        if all((A[i]>>j)&1 for i,j in combinations(vv,2)):
            yield sum(1<<i for i in vv)

def diagonal(A,s,t):
    n=len(A)
    full=(1<<n)-1
    B=tuple(full ^ mask ^ (1<<i) for i,mask in enumerate(A))
    red=list(cliques(A,s-1))
    blue=list(cliques(B,t-1))
    # Podzbiory wyznaczające nowe czerwone krawędzie, każdy raz.
    for S in range(full+1):
        if not any((S&f)==f for f in red):
            yield S, sum((S&f)==0 for f in blue)

def add(A,S):
    bit=1<<len(A)
    return tuple(m | (bit if (S>>i)&1 else 0) for i,m in enumerate(A))+(S,)

def labels(A):
    c=tuple(m.bit_count() for m in A)
    for _ in range(3):
        q=[(c[i],tuple(sorted(c[j] for j in range(len(A)) if m>>j&1))) for i,m in enumerate(A)]
        d={u:j for j,u in enumerate(sorted(set(q)))}
        c=tuple(d[u] for u in q)
    return tuple(sorted(q)),c

def iso(A,B,a,b):
    # Usuwamy graf tylko po znalezieniu pełnej bijekcji zachowującej krawędzie.
    seq=sorted(range(len(A)),key=lambda i:a.count(a[i]))
    mapping={}
    def rec(k,used):
        if k==len(seq): return True
        i=seq[k]
        for j in range(len(B)):
            if used>>j&1 or a[i]!=b[j]: continue
            if any(((A[i]>>u)^(B[j]>>v))&1 for u,v in mapping.items()): continue
            mapping[i]=j
            if rec(k+1,used|(1<<j)): return True
            del mapping[i]
        return False
    return rec(0,0)

def calculate(s,t):
    graphs=[()]
    n=0
    print('s t n classes columns rank nullity')
    while graphs:
        out=defaultdict(list)
        count=nullity=0
        for A in graphs:
            for S,d in diagonal(A,s,t):
                count+=1
                if d: continue
                nullity+=1
                B=add(A,S)
                key,b=labels(B)
                bucket=out[key]
                if not any(iso(B,C,b,c) for C,c in bucket): bucket.append((B,b))
        print(s,t,n,len(graphs),count,count-nullity,nullity)
        graphs=[B for bucket in out.values() for B,_ in bucket]
        n+=1
    return n

if __name__=='__main__':
    for t in (3,4,5):
        print(f'R(3,{t}) = {calculate(3,t)}')
