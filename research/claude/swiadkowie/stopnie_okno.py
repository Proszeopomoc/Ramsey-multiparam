import gzip,sys,collections
def g6(line):
    b=[c-63 for c in line.strip().encode()]
    n=b[0]; bits=[]
    for x in b[1:]:
        for i in range(5,-1,-1): bits.append((x>>i)&1)
    adj=[0]*n; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: adj[i]|=1<<j; adj[j]|=1<<i
            k+=1
    return n,adj
for fn,lo,hi in [('data/r37_22.g6',4,6),('data/r38_27.g6.gz',4,7),('data/r45_24.g6.gz',6,13)]:
    op=gzip.open if fn.endswith('gz') else open
    cnt=collections.Counter(); mx=collections.Counter(); N=0
    with op(fn,'rt') as f:
        for line in f:
            n,adj=g6(line); N+=1
            d=[bin(a).count('1') for a in adj]
            for x in set(d): cnt[x]+=1
            mx[(min(d),max(d))]+=1
    print(fn,'n=',n,'grafow',N,'okno z R:',lo,'..',hi)
    print('  stopien -> ile grafow ma taki wierzcholek:',dict(sorted(cnt.items())))
    print('  (min,max):',dict(sorted(mx.items())))
