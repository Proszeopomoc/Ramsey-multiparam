# Zegar na m wierzchołkach + o „obcych” (27.12.2026), wyniki DRAT VERIFIED
`gen.py m o`: m wierzchołków tworzy dokładny zegar (kolor zależy tylko od odległości na okręgu Z_m), a o wierzchołków ma dowolne krawędzie.
Etykiety są dowolne, więc SAT ⇔ istnieje graf (5,5,m+o), który zawiera **indukowany cyrkulant** na m wierzchołkach. Dotyczy to wszystkich grafów, nie tylko znanego katalogu.
| n = 42 | n = 43 |
|---|---|
| 41+1, 40+2, 39+3, 38+4, 37+5, 36+6, 35+7, 34+8, 33+9: UNSAT | 41+2, 40+3, 39+4, 38+5, 37+6, 36+7, 35+8, 34+9, 33+10: UNSAT |
Każdy wynik ma dowód sprawdzony przez drat-trim (`wyniki2.txt`).
**Twierdzenie:** żaden graf (5,5,42) ani (5,5,43) nie zawiera indukowanego cyrkulantu na 33 lub więcej wierzchołkach.
Rozróżnienia 42 od 43 to jeszcze nie daje, bo przy 42 też wszystko jest UNSAT. Próg, przy którym 42 staje się SAT, leży poniżej 33.
Wniosek o strukturze: 82% zgodności z zegarem w grafach na 42 to wady **rozproszone** po całym grafie, a nie dokładny zegar plus kilku intruzów.
W najlepszych grafach około 106–113 wadliwych krawędzi skupia się na kilku długościach cięciw (np. w grafie 19: odległości 1, 11 i 19) i przy obcym wierzchołku.
