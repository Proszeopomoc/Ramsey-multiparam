# Partition 2+3 and pair compatibility
Assume a (5,5)-Ramsey graph on 43 vertices. Degrees a,b in [18,24].
For an adjacent pair, common neighbors c satisfy max(0,a+b-43)<=c<=min(a-1,b-1,13). The upper bound 13 follows from R(3,5)=14 and the 2+3 partition of K5.
For a nonadjacent pair, max(0,a+b-41)<=c<=min(a,b,a+b-28), by applying the edge bound to the complement. All 28 unordered degree pairs permit both adjacency types at this level. No exclusion of entire degree-pair classes.
Computed table (degrees, edge c interval, nonedge c interval):
18,18: 0..13 | 0..8
18,19: 0..13 | 0..9
18,20: 0..13 | 0..10
18,21: 0..13 | 0..11
18,22: 0..13 | 0..12
18,23: 0..13 | 0..13
18,24: 0..13 | 1..14
19,19: 0..13 | 0..10
19,20: 0..13 | 0..11
19,21: 0..13 | 0..12
19,22: 0..13 | 0..13
19,23: 0..13 | 1..14
19,24: 0..13 | 2..15
20,20: 0..13 | 0..12
20,21: 0..13 | 0..13
20,22: 0..13 | 1..14
20,23: 0..13 | 2..15
20,24: 1..13 | 3..16
21,21: 0..13 | 1..14
21,22: 0..13 | 2..15
21,23: 1..13 | 3..16
21,24: 2..13 | 4..17
22,22: 1..13 | 3..16
22,23: 2..13 | 4..17
22,24: 3..13 | 5..18
23,23: 3..13 | 5..18
23,24: 4..13 | 6..19
24,24: 5..13 | 7..20
Global exact identity: sum over unordered pairs c(u,v)=sum over vertices binom(d(v),2). Sum over edges c(u,v)=3*T(G). For triangles, common neighborhood is independent (otherwise K5), hence size <=4. These identities motivate higher-order consistency rather than fitting.
No Lean compilation, no new Ramsey bound. Inputs R(3,5)=14 and R(4,5)=25 assumed.
