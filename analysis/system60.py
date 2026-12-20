# Base 60 test. A base only relabels numbers; the arithmetic part of a base-60 digit is
# the residue mod 60 (last digit) and the quotient. Test both on Ramsey data.
import sys; sys.argv=['x']
exec(open('analysis/bramka.py').read().split("out=[]")[0])
def b60(x):
    d=[]
    while True:
        d.append(x%60); x//=60
        if not x: break
    return ";".join(map(str,reversed(d)))
exact={'R(3,3)':6,'R(3,4)':9,'R(3,5)':14,'R(3,6)':18,'R(3,7)':23,'R(3,8)':28,'R(3,9)':36,'R(4,4)':18,'R(4,5)':25}
out=[]
def say(x): print(x,flush=True); out.append(x)
say("Exact Ramsey numbers: decimal | base 60 | mod 12 | mod 5 | mod 60")
for k,v in exact.items(): say(f"  {k} = {v:3d} | {b60(v):>5s} | {v%12:2d} | {v%5} | {v%60}")
say("  (all values < 60, so in base 60 each is a single digit = the number itself)")
for n in [53,50,46,43]:
    a60=[r for r in range(60) if feasible(n,[('E',60,r)])]
    a12=[r for r in range(12) if feasible(n,[('E',12,r)])]
    t60=[r for r in range(60) if feasible(n,[('TR',60,r)])]
    say(f"\nhypothetical (5,5) graph on n = {n}: red-edge count E mod 60: {len(a60)}/60 classes survive; "
        f"E mod 12: {len(a12)}/12; red triangles mod 60: {len(t60)}/60")
open('results/system60.txt','w').write("\n".join(out)+"\n")
