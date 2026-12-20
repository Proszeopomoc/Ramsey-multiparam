# Is there a structural link between the sequence's characteristic primes and the
# primes that build record Ramsey graphs?  Both live in the multiplicative group mod p.
import math
def mulmod(a,b,p): return ((a[0]*b[0]-a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
def order(z,p,cap=10**6):
    w=mulmod(z,(1,0),p); n=1
    while w!=(1%p,0):
        w=mulmod(w,z,p); n+=1
        if n>cap: return None
    return n
def axis(p):
    if p in (2,5,13): return None
    oa,ob=order((8,1),p),order((-4%p,7),p)
    if not oa or not ob: return None
    L=oa*ob//math.gcd(oa,ob)
    if L>300000: return None
    A=[(1%p,0)];  B=[(1%p,0)]
    for _ in range(oa-1): A.append(mulmod(A[-1],(8,1),p))
    for _ in range(ob-1): B.append(mulmod(B[-1],(-4%p,7),p))
    h=sum(1 for n in range(L) if A[n%oa][0]==0 and B[n%ob][0]==0 and A[n%oa][1] and B[n%ob][1])
    return h,L,oa,ob
pr=[p for p in range(3,300) if all(p%d for d in range(2,int(p**.5)+1))]
one=[];many=[];none=[]
for p in pr:
    r=axis(p)
    if r is None: continue
    (none if r[0]==0 else (one if r[0]==1 else many)).append(p)
print("single axis hit (orbits close inside F_p):",one)
print("  of these, p = 1 mod 4:",[p for p in one if p%4==1],"| p = 3 mod 4:",[p for p in one if p%4==3])
print("\nmany axis hits:",many[:14],"...")
print("  of these, p = 1 mod 4:",[p for p in many if p%4==1],"| p = 3 mod 4:",len([p for p in many if p%4==3]),"primes")
print("\nno axis at all:",none)
print("  of these, p = 1 mod 4:",[p for p in none if p%4==1])
