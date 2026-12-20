# The sequence itself: safe primes.  Growth, gaps, density, and the consequence our
# theorem predicts — safe primes should be POOR orders for circulant Ramsey graphs,
# because their only multiplier group is {1,-1}.
def fac(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def isp(n): return n>1 and len(fac(n))==1 and list(fac(n).values())[0]==1
out=[]
def say(x): print(x,flush=True); out.append(x)
SP=[p for p in range(3,3000) if isp(p) and isp((p-1)//2)]
PR=[p for p in range(3,3000) if isp(p)]
say(f"Safe primes below 3000 ({len(SP)} of {len(PR)} primes = {100*len(SP)/len(PR):.1f}%):")
say("  "+", ".join(map(str,SP)))
say(f"\nGaps between consecutive safe primes: {[SP[i+1]-SP[i] for i in range(len(SP)-1)]}")
say("\nDensity by decade:")
for a,b in [(1,100),(100,500),(500,1000),(1000,2000),(2000,3000)]:
    s=len([p for p in SP if a<=p<b]); t=len([p for p in PR if a<=p<b])
    say(f"  {a:5d}-{b:5d}: {s:3d} safe of {t:3d} primes = {100*s/t:4.1f}%")
say("\nHow many usable multiplier subgroups does each prime give?")
say("  (number of divisors of (p-1)/2 = number of subgroups H with -1 in H)")
say("  p   | (p-1)/2 | #subgroups | safe?")
for p in [5,7,11,13,17,19,23,29,31,37,41,47,101,109,281,373]:
    q=(p-1)//2; nd=1
    for e in fac(q).values(): nd*=e+1
    say(f" {p:4d} | {q:7d} | {nd:10d} | {isp(q)}")
open('results/ciag_bezpieczne.txt','w').write("\n".join(out)+"\n")
