# Zarodki „zegar + uwolnione kłopotliwe odległości”: dla dobrego zegaru S zwalniamy m odległości najczęściej biorących udział w złych K5.
import sys, itertools, json, collections
n=int(sys.argv[1]); h=n//2; ks=[int(x) for x in sys.argv[2].split(',')]
dd=lambda a,b:min((a-b)%n,(b-a)%n)
seen=set()
for line in open(sys.argv[3]):
    p=line.split(); S=set(map(int,p[1:]))
    inv=collections.Counter()
    for q in itertools.combinations(range(1,n),4):
        P=(0,)+q; ds=[dd(a,b) for a,b in itertools.combinations(P,2)]; col={d in S for d in ds}
        if len(col)==1: inv.update(set(ds))
    order=[d for d,_ in inv.most_common()]+[d for d in range(1,h+1) if d not in inv]
    for k in ks:
        free=set(order[:h-k]); seed=sorted([d,int(d in S)] for d in range(1,h+1) if d not in free)
        key=json.dumps(seed)
        if key not in seen: seen.add(key); print(key)
