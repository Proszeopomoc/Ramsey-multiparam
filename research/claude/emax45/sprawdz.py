from itertools import combinations
E={}
for l in open('wynik_emax_grafy.txt'):
    if l.startswith('GRAF'):
        a=[int(x,16) for x in l.split()[1:]]; n=len(a); R=lambda i,j:a[i]>>j&1
        assert all(R(i,j)==R(j,i) for i in range(n) for j in range(n)) and not any(R(i,i) for i in range(n))
        r=any(all(R(i,j) for i,j in combinations(q,2)) for q in combinations(range(n),4)); b=any(not any(R(i,j) for i,j in combinations(q,2)) for q in combinations(range(n),5)); e=sum(bin(x).count('1') for x in a)//2
        print(n,'krawedzi',e,'czerwona K4',r,'niebieska K5',b); E[n]=max(E.get(n,0),e if not(r or b) else 0)
E[24]=132; from math import comb
for n in (48,47,46,45,44,43):
    print('n=',n,[(d,n-1-d,'prog',comb(n-1-d,2)+d*d-n*d/2,'jest',E[d]+E[n-1-d]) for d in range(24,(n-1)//2-1+((n-1)%2),-1) if d in E and n-1-d in E and d>=n-1-d])
