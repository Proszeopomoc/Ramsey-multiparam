 # Exact small-instance experiment

Labeled R(5,5)-admissible counts for n=0..7: 1,1,2,8,64,1022,32424,2028536. Exhaustive Python enumeration for n=5..7; n<5 unrestricted. Reproduction:

```python
import itertools
import sympy as sp
a=[1,1,2,8,64]
for n in range(5,8):
    edges=list(itertools.combinations(range(n),2))
    masks=[sum(1<<edges.index(p) for p in itertools.combinations(s,2)) for s in itertools.combinations(range(n),5)]
    a.append(sum(all(g&m not in (0,m) for m in masks) for g in range(1<<len(edges))))
H=sp.Matrix(4,4,lambda i,j:a[i+j])
assert H.det()==252476
```

Nonzero determinant excludes homogeneous constant-coefficient linear recurrences of order <=3 valid from n=0. It does not exclude eventual recurrences or variable coefficients. Since the sequence is eventually zero, a finite recurrence exists trivially; its minimal order from n=0 equals the last nonzero index plus one, by triangular Hankel rank or backward substitution. Thus determining that order is equivalent to determining R(5,5), not an independent shortcut. If S_42>0, q_42=S_43/S_42; proving q_42=0 requires uniform extension obstruction. No new Ramsey bound or Lean verification.
