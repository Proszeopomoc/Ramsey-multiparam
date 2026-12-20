# Characteristic primes: the Skolem order-6 sequence vs the Ramsey record primes.
# Sequence u(n) = 4Re((-4+7i)^n) + 8Re((8+i)^n) + n,  A=8+i, B=-4+7i, |A|=|B|=sqrt(65).
# A prime p is "characteristic" for the sequence when the two orbits share a modular
# axis: Re(A^n) = Re(B^n) = 0 (mod p) for some n, with the imaginary parts nonzero.
# That is what makes a p-adic sieve step possible.
def mulmod(a,b,p):            # Gaussian integers mod p
    return ((a[0]*b[0]-a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
def orbit(z,p,cap=20000):
    o=[]; w=(1%p,0)
    for n in range(cap):
        o.append(w); w=mulmod(w,z,p)
        if w==(1%p,0): break
    return o
def axis(p):
    if p in (2,5,13): return None          # p | norm 65 or p = 2
    A=orbit((8,1),p); B=orbit((-4%p,7),p)
    la,lb=len(A),len(B)
    import math
    L=la*lb//math.gcd(la,lb)
    if L>200000: return None
    hits=[n for n in range(L) if A[n%la][0]==0 and B[n%lb][0]==0 and A[n%la][1] and B[n%lb][1]]
    return (len(hits),L,la,lb,hits[:3])
sieve=[p for p in range(2,300) if all(p%d for d in range(2,int(p**.5)+1))]
good=[]
print("primes where both orbits vanish on a common modular axis (the sequence's sieve step):")
for p in sieve:
    r=axis(p)
    if r and r[0]:
        good.append(p)
        print(f"  p={p:3d}  axis hits {r[0]:4d} of period {r[1]:6d}  (orders {r[2]},{r[3]})  first n = {r[4]}")
print("\ncharacteristic primes of the sequence:",good)
