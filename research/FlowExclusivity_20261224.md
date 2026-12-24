# Flow and exclusivity hypotheses
For K_{s,t}, biadjacency B is all ones. BB^T=t J_s and B^T B=s J_t. Both have sole nonzero eigenvalue st. Number of length-two walks starting at any vertex is st; total closed length-four walks is 2(st)^2. Walks may repeat vertices.
If simultaneous active edges must have disjoint endpoints, configurations are matchings. Count M(s,t)=sum_{j=0..min(s,t)} C(s,j)C(t,j)j!. Unrestricted edge subsets count 2^(st). For K3,4, M=73, full left saturation=24. For diagonal cases computed with BigInt:
k,k,(st)^2,unrestricted,matchings,perfect matchings
2,2,16,16,7,2
3,3,81,512,34,6
4,4,256,65536,209,24
5,5,625,33554432,1546,120
6,6,1296,68719476736,13327,720
7,7,2401,562949953421312,130922,5040
8,8,4096,18446744073709551616,1441729,40320
9,9,6561,2417851639229258349412352,17572114,362880
10,10,10000,1267650600228229401496703205376,234662231,3628800
Exclusivity is an additional model assumption, not a property of ordinary Ramsey colorings. A single moving token is different from a simultaneous matching of multiple tokens. Neither model yields Ramsey thresholds yet. No Lean compilation.
