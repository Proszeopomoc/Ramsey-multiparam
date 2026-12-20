# Where do 5, 7, 11, 23 come from, and why are 13, 17, 19 skipped?
def fac(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def isp(n): return n>1 and len(fac(n))==1 and list(fac(n).values())[0]==1
def fs(n): return "*".join(f"{p}^{e}" if e>1 else str(p) for p,e in fac(n).items())
out=[]
def say(x): print(x,flush=True); out.append(x)
say("Why these and not 13, 17, 19:  everything turns on whether (p-1)/2 is prime.")
say("  p  | (p-1)/2 | factors    | safe prime?")
for p in [5,7,11,13,17,19,23,29,31,37,41,43,47]:
    say(f" {p:3d} | {(p-1)//2:7d} | {fs((p-1)//2):10s} | {isp((p-1)//2)}")
say("\n13, 17, 19 are 'characteristic' in other ways (13 and 17 carry record Ramsey graphs),")
say("but for THIS property only one thing counts: (p-1)/2 must be prime. For 13 it is 6 = 2*3,")
say("for 17 it is 8 = 2^3, for 19 it is 9 = 3^2 — all composite, so they are not skipped by")
say("accident, they simply have richer multiplier groups.")

say("\nCUNNINGHAM CHAIN: the numbers 5, 11, 23 are links of one chain p -> 2p+1")
chain=[2]
while isp(2*chain[-1]+1): chain.append(2*chain[-1]+1)
say(f"  2 -> 5 -> 11 -> 23 -> 47 : {chain}  (stops because 2*47+1 = 95 = 5*19 is not prime)")
say("  and 7 comes from the short chain 3 -> 7  (2*7+1 = 15 = 3*5 is not prime)")
say("  so our four numbers are exactly the two chains that start at 2 and at 3.")

say("\nFIBONACCI / LUCAS check (honest, with the misses shown):")
F=[1,1]
while F[-1]<300: F.append(F[-1]+F[-2])
L=[2,1]
while L[-1]<300: L.append(L[-1]+L[-2])
say(f"  Fibonacci: {sorted(set(F))[:12]}  -> of 5,7,11,23 only 5 is one")
say(f"  Lucas:     {sorted(set(L))[:12]}  -> 7 and 11 are, 5 and 23 are not")
say("  So neither sequence matches the set; the chain explanation does.")

say("\nSAFE PRIMES up to 300 (the full family this belongs to):")
sp=[p for p in range(3,300) if isp(p) and isp((p-1)//2)]
say(f"  {sp}")
say(f"  count: {len(sp)} of {len([p for p in range(3,300) if isp(p)])} primes below 300")
open('results/piec_siedem.txt','w').write("\n".join(out)+"\n")
