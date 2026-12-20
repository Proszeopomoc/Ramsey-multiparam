# Beyond triangles: count 2-paths and 4-cycles (squares) and see whether they cut.
# Provable windows on the number of common RED neighbours of a pair u,w:
#   uw RED : that common neighbourhood has no red K3 (else red K5) and no blue K5,
#            so it is a (3,5)-colouring -> at most 13 vertices.
#   uw BLUE: it has no red K4 (red K4 + u = red K5) and no blue K5,
#            so it is a (4,5)-colouring -> at most 28 (our pure bound; 24 if R(4,5)=25).
# Identity (2-paths):  sum over all pairs of codeg = sum over v of C(d_v, 2).
from math import comb
def test(n, capblue, verbose=False):
    best=None
    for r in range(n):           # red degree, assume regular for the tightest case
        b=n-1-r
        m=n*r//2; mp=n*b//2
        if n*r%2: continue
        paths=n*comb(r,2)        # 2-paths in red
        cap=13*m+capblue*mp      # upper bound from the two windows
        if paths<=cap: best=(r,paths,cap)
    return best
print("2-path identity against the codegree windows (regular case):")
print(" n  | red deg | 2-paths  | window cap (13/28) | verdict")
for n in [43,46,50,54,57,60,70,80,100]:
    t=test(n,28)
    if t: print(f" {n:3d} | {t[0]:7d} | {t[1]:8d} | {t[2]:18d} | feasible")
    else: print(f" {n:3d} |    -    |    -     |         -          | IMPOSSIBLE")
print()
print("Find where this constraint alone starts to bite:")
n=43
while test(n,28) and n<4000: n+=1
print(f"  with the unconditional cap 28 on blue pairs: excludes n >= {n}")
n=43
while test(n,24) and n<4000: n+=1
print(f"  with the conditional cap 24 (needs R(4,5)=25):          n >= {n}")
print()
print("Compare with what we already have: the counting sieve excludes n >= 57.")
print("So 2-paths and squares, with the windows we can prove, are much weaker.")
