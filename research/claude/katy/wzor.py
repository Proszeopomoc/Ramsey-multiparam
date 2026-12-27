import itertools
n=43;S={1,2,3,6,8,9,10,12,14,17,21}
d=lambda a,b:min(abs(a-b),n-abs(a-b))
out=set()
for q in itertools.combinations(range(1,n),4):
    p=(0,)+q;c={d(a,b) in S for a,b in itertools.combinations(p,2)}
    if len(c)==1:
        arcs=[p[1]-p[0],p[2]-p[1],p[3]-p[2],p[4]-p[3],n-p[4]]
        out.add((tuple(arcs),'czerwona' if True in c else 'niebieska'))
for a,c in sorted(out): print('łuki',a,'kąty łuków',[round(x*360/n,1) for x in a],c)
