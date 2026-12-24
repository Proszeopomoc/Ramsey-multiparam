# State compatibility at n=43
Assume a graph G on 43 vertices with neither K5 nor independent 5-set. Standard R(4,5)=25 implies 18<=d<=24. State x=d-18 lies in 0..6.
Complement maps x to 6-x. Isomorphism preserves state histogram, but equal histograms do not imply isomorphism.
Handshake: sum x is even (43*18 is even), so h1+h3+h5 is even.
Adjacent twins (equal neighborhoods outside the pair) have common neighborhood of size d-1>=17. It contains neither triangle (would extend to K5) nor independent 5-set. R(3,5)=14 gives contradiction.
Nonadjacent twins become adjacent twins in complement, hence impossible as well.
More generally for an edge uv common neighbors c<=13; for a nonedge common nonneighbors <=13. For a nonedge, common nonneighbors =41-d(u)-d(v)+c, so c<=d(u)+d(v)-28.
For an edge common nonneighbors =43-d(u)-d(v)+c.
These constraints do not prove nonexistence. Pairwise neighborhood constraints and global consistency are next.
No Lean compilation or graph enumeration performed. Exact Ramsey inputs assumed. Literature novelty not verified.
