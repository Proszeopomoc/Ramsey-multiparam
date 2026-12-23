# D2: vertex cover <=2
n=k+2, k>=4. Let F(m)=2^m-1-m-C(m,2), (n)_r falling factorial. U(n) counts labeled graphs with vertex cover <=2. Any vertex degree >=3 belongs to every cover of size <=2. Classify by number of such vertices.
H2=C(n,2)*(F(n-2)^2+(F(n-2)+C(n-2,2))^2). Two forced vertices, edge between them absent/present, remaining independent.
H1=n*((1+C(n-1,2))*F(n-1)+(n-1)*C(n-2,2)*F(n-2)). One forced vertex, residual graph empty, one edge, or two-edge star; in last case star center cannot be adjacent to forced vertex.
L=1+C(n,2)+(n)_4/8+(n)_3/2+(n)_4/2+(n)_5/2+(n)_3/6+(n)_4/8+(n)_5/4+(n)_6/8. Max degree <=2: empty, edge, two disjoint edges, P3,P4,P5,C3,C4,P3+edge, two P3 respectively. All have cover <=2, and list exhaustive by additive cover number of path/cycle components.
U=H2+H1+L. Since opposite monochromatic k-cliques share >=k-2>=2 vertices, their events disjoint. B2=2U, S_k(k+2)=2^C(n,2)-2U.
Independent JS full labeled enumeration with masks of k-subsets verified n=6: H2=2190,H1=1956,L=996,U=5142,S=22484; n=7: H2=19572,H1=11424,L=3312,U=34308,S=2028536.
Generalization D_d corresponds to vertex cover <=d. Opposite color events disjoint only guaranteed k>=d+2. Vertices of degree >d forced in every cover <=d. D3 next; no proof of efficient arbitrary d, no Lean formalization. main unchanged.