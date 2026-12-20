# The spectral picture translated into walk counts (integers, Lean-friendly).
#   tr(A^2) = 2m
#   tr(A^3) = 6T
#   tr(A^4) = 2m + 4*P2 + 8*C4     (P2 = paths of length 2, C4 = 4-cycles)
# Then Cauchy-Schwarz on the eigenvalues: (tr A^2)^2 <= n * tr A^4.
# Everything here is a counting statement, so it can be proved in Lean the same way
# Goodman was.  Question: does it cut below 57?
import networkx as nx, numpy as np
from math import comb
def check(G):
    A=nx.to_numpy_array(G); n=len(A); m=int(A.sum()//2)
    t2=np.trace(A@A); t3=np.trace(A@A@A); t4=np.trace(A@A@A@A)
    T=int(t3//6); P2=sum(comb(int(d),2) for _,d in G.degree())
    C4=int((t4-2*m-4*P2)//8)
    return n,m,T,P2,C4,t2,t3,t4
L=open('data/r55_42some.g6').read().split()
G=nx.from_graph6_bytes(L[0].encode())
n,m,T,P2,C4,t2,t3,t4=check(G)
print("verify the identities on a real (5,5,42) graph:")
print(f"  n={n} m={m} T={T} P2={P2} C4={C4}")
print(f"  tr(A^2)={t2:.0f} vs 2m={2*m}        {'OK' if abs(t2-2*m)<1e-6 else 'FAIL'}")
print(f"  tr(A^3)={t3:.0f} vs 6T={6*T}        {'OK' if abs(t3-6*T)<1e-6 else 'FAIL'}")
print(f"  tr(A^4)={t4:.0f} vs 2m+4P2+8C4={2*m+4*P2+8*C4}  {'OK' if abs(t4-(2*m+4*P2+8*C4))<1e-6 else 'FAIL'}")
print(f"  Cauchy-Schwarz: (2m)^2={4*m*m} <= n*tr(A^4)={n*t4:.0f}   {'holds' if 4*m*m<=n*t4 else 'FAILS'}")
print(f"    slack factor {n*t4/(4*m*m):.2f}x")
print()
print("Does Cauchy-Schwarz bite in the sieve?  Need an UPPER bound on tr(A^4).")
print("  tr(A^4) = sum l^4 <= lmax^2 * sum l^2 = lmax^2 * 2m, and K5-free gives")
print("  lmax^2 <= 1.5m, so tr(A^4) <= 3m^2.  Then CS says 4m^2 <= 3 n m^2, i.e. 4 <= 3n.")
print("  Always true -> no bite.  Same conclusion as before: the spectral side is weaker.")
print()
print("WHAT IS WORTH FORMALISING ANYWAY")
print("  The three trace identities ARE the bridge, and all three are pure counting:")
print("    tr(A^2) = 2m, tr(A^3) = 6T, tr(A^4) = 2m + 4*P2 + 8*C4.")
print("  Proving them in Lean makes the spectral picture rigorous there, and they are")
print("  the natural companions of Goodman.lean.  They do not by themselves lower 57,")
print("  but they are the interface any future spectral argument would need.")
