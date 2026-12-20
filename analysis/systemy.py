# Does the base change anything? (1) the key fraction of the R(5,5) <= 57 proof,
# 28*26/3 red triangles, written in bases 10, 60, 30, 12, 3, 2;  (2) residues mod 30,
# 12, 3, 2 of the counts of a hypothetical (5,5)-graph.
import sys; sys.argv=['x']
exec(open('analysis/bramka.py').read().split("out=[]")[0])
from fractions import Fraction
def frac_in_base(fr,b,digits=8):
    ip=fr.numerator//fr.denominator; r=fr-ip
    def ib(x):
        d=[]
        while True:
            d.append(x%b); x//=b
            if not x: break
        return ";".join(map(str,reversed(d))) if b>10 else "".join(map(str,reversed(d)))
    s=ib(ip)+"."; seen=0
    for _ in range(digits):
        r*=b; d=r.numerator//r.denominator; r-=d; s+=(str(d)+(";" if b>10 else ""))
        if r==0: return s.rstrip(";")+"  (terminates)"
    return s+"...  (repeats)"
out=[]
def say(x): print(x,flush=True); out.append(x)
x=Fraction(28*26,3)
say("Red triangles forced in a (4,5)-colouring of 28 vertices with 182 edges: 28*26/3")
for b in [10,60,30,12,3,2]:
    say(f"  base {b:2d}: {frac_in_base(x,b)}   integer? {x.denominator==1}")
say("\nResidues of a hypothetical (5,5)-graph's counts that survive all formulas:")
for n in [53,46,43]:
    line=f"  n = {n}:"
    for M in [30,12,3,2]:
        a=[r for r in range(M) if feasible(n,[('E',M,r)])]
        t=[r for r in range(M) if feasible(n,[('TR',M,r)])]
        line+=f"  mod {M}: E {len(a)}/{M}, T {len(t)}/{M} |"
    say(line)
open('results/systemy.txt','w').write("\n".join(out)+"\n")
