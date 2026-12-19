# Portrait of a hypothetical (5,5)-colouring on n vertices, from pure counting only.
import sys; sys.path.insert(0,'.')
from sito_rekurencyjne import E
from math import comb
print(" n | red degrees allowed | red edges [min,max] of all C(n,2)")
for n in range(42,58):
    ds=[d for d in range(n) if E(4,5,d) and E(4,5,n-1-d)]
    e=E(5,5,n)
    print(f"{n:2d} | {ds[0]}..{ds[-1]} | {e} of {comb(n,2)}")
print("\nRigid families (min = max edges) in the recursion:")
for (s,t) in [(3,3),(3,4),(3,5),(4,4),(4,5)]:
    m=1
    while E(s,t,m): m+=1
    last=E(s,t,m-1)
    print((s,t),"largest m =",m-1,"edges",last,"rigid" if last[0]==last[1] else "")
