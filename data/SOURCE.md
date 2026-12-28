# Data sources

Ramsey graphs from Brendan McKay's combinatorial data page:
https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

Files used (SHA-256 in `SHA256SUMS.txt`): r34_8, r35_13, r36_17, r37_22, r39_35,
r44_16, r44_17, r45_24 (not committed, 17 MB; download it from the page above),
r46_35some, r55_42some.

The Exoo K42 colouring used in `lean/RamseyCore/Exoo42.lean` comes from the
author's file `exoo42_adjacency_matrix.txt`; it is one of the known
Ramsey(5,5,42)-graphs.

## Dodane 28.12.2026 (Claude, na prośbę M. Machury: wszystkie dane obliczeń jawnie w repozytorium)
- `r36_16.g6.gz`: wszystkie grafy Ramseya (3,6) na 16 wierzchołkach (2576 grafów).
- `r38_27.g6.gz`: wszystkie grafy Ramseya (3,8) na 27 wierzchołkach (477 142 grafów).
- `r45_24.g6.gz`: wszystkie grafy Ramseya (4,5) na 24 wierzchołkach (352 366 grafów; SHA-256 rozpakowanego pliku zaczyna się od 83ca4028f206b2fa).
Źródło: strona danych B. McKaya (users.cecs.anu.edu.au/~bdm/data/ramsey.html), pobrane przez M. Machurę. Sumy kontrolne są w `SHA256SUMS.txt`.
