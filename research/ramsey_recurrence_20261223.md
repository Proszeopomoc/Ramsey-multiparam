# Ramsey recurrence research — 2026-12-23

## Exact identities
Let A(n)=2^(n(n-1)/2) count labeled simple graphs. A(n+1)=2^n A(n); A(n)A(n+2)=2 A(n+1)^2. B(n)=log2 A(n) has minimal constant-coefficient recurrence order 3, characteristic polynomial (x-1)^3. A itself has no finite constant-coefficient linear recurrence (superexponential growth).

Let R_n be labeled graphs on [n] with neither a clique nor independent set of size 5, and S_n=|R_n|. For G in R_n let E(G) count subsets X of [n] such that X contains no 4-clique and its complement contains no independent 4-set. These are precisely valid neighborhoods of a new vertex. Restricting to [n] is unique, so S_(n+1)=sum_{G in R_n} E(G). In particular 0 <= S_(n+1) <= 2^n S_n and zero is absorbing.

## New reduction: local Boolean constraints
For each 4-clique C of G impose OR_{v in C} (not x_v); for each independent 4-set I impose OR_{v in I} x_v. E(G) is the exact model count of this CNF. Complementation swaps the two clause types. A global proof that every G in R_42 has unsatisfiable extension CNF implies R(5,5)<=43. Together with a verified 42-vertex witness this gives equality. No completeness of a known catalog may be assumed.

## Research plan
1. Establish exact small-instance counts and extension-degree distributions; distinguish labeled counts from isomorphism classes.
2. Seek aggregate identities or certified inequalities using counts of 4-cliques, independent 4-sets and their overlaps; scalar S_n alone does not determine the extension sum by the identity above.
3. Investigate recurrence of filtered counts or auxiliary state vectors. Do not infer a recurrence from five values; zero tails make finite-order recurrences vacuous unless independently derived.
4. Seek a uniform unsatisfiability certificate for all 42-vertex admissible graphs, then formalize in Lean 4 without new axioms or sorry.

Status: identities proved by elementary reasoning; no new Ramsey bound, no Lean compilation, no catalog completeness claim. Prior decimal expansions should be regenerated from exact integer powers before use.
