# Mixed Ramsey interaction operator — 2026-12-24

Define R(s,t) as the ordinary two-color Ramsey number. For s,t>=3 define D(s,t)=R(s,t)-R(s-1,t)-R(s,t-1)+R(s-1,t-1).
Using R(2,t)=t and symmetry, telescoping gives the exact identity R(s,t)=s+t-2+sum_{i=3..s,j=3..t} D(i,j). No independence or positivity assumption is needed.

## Arithmetic control
Computed in JavaScript from standard exact Ramsey values (input values not independently literature-verified in this run):
3, 3, 2
3, 4, 2
3, 5, 4
3, 6, 3
3, 7, 4
3, 8, 4
3, 9, 7
4, 4, 6
4, 5, 2

D(5,5)=R(5,5)-32. Thus 43 corresponds to 11, 44 to 12, 45 to 13, 46 to 14; these are conditional alternatives, not predictions.

The 2x2 principal block [[2,2],[2,6]] has determinant 8, so a single separable product D(s,t)=f(s)f(t) is impossible. The known cross entries D(3,5)=4 and D(4,5)=2 also contradict coordinatewise monotonicity in s. The third row is not known to be positive semidefinite; imposing PSD would be an additional hypothesis. If PSD, Schur complement gives D(5,5)>= [4,2] A^{-1} [4,2]^T =9, which does not distinguish 43 from larger alternatives. PSD is not established.

## Next tests
Compare symmetric low-rank models, discrete recurrences and local interaction rules on known entries; hold out known entries before fitting, and keep R(5,5) out of fitting. Distinguish exact identities, fitted predictions, and rigorous bounds. Seek combinatorial interpretation of mixed differences rather than assuming physical analogy. No Lean compilation or global Ramsey proof performed.
