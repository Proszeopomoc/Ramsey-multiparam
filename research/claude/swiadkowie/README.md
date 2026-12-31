# Świadkowie twardości — laboratorium na pełnych katalogach (31.12.2026)

Cel (M. Machura): uniwersalne prawo wiążące twardość, luz, pojemność i przecięcia świadków, które wykluczy |B| = 17
(wierzchołek stopnia 24 w dobrym K42) i przeniesie się na kolejne stopnie. Udowodnione w Lean: `Swiadek.lean`, `Stopien21.lean`.

## Pomiar 1 — okno stopni (`stopnie_okno.py`, `wyniki_okno.txt`)
W pełnych katalogach (3,7,22), (3,8,27), (4,5,24) występuje **każdy** stopień dozwolony przez R, w tym maksymalny
(6, 7 i 13). W znanym katalogu (5,5,42) (656 grafów; pełność nieudowodniona) stopnie 19–22 z okna 17–24.

## Pomiar 2 — odpowiednik stopnia 24 w (4,5,24) (`swiadkowie45.py`, `wyniki_swiadkowie45.txt`)
Wierzchołek stopnia 13 w (4,5,24): A = pełne czerwone sąsiedztwo (3,5,13), wszystkie niebieskie krawędzie przy v twarde,
B = 10 wierzchołków. Świadek = czerwona krawędź A, z którą x jest czerwono połączony; pojemność P(e) ≤ 3 (ten sam dowód co w `Swiadek`).
* 961 grafów, 1034 takie wierzchołki; każdy x ma ≥ 4 świadków;
* pojemność wysycona: P(e) = 3 dla 18988 z 26884 czerwonych krawędzi A;
* para ze wspólnym świadkiem: zawsze niebieska (27927, zgodnie z twierdzeniem); bez wspólnego: czerwona 17175, niebieska 1428.

Wniosek (dowód, nie hipoteza): układ „pełne sąsiedztwo + twardość + świadkowie + pojemność ≤ 3 + sprzeczność par” **istnieje** piętro niżej.
Prawo, które wyklucza |B| = 17 w (5,5,42), musi więc zawierać coś, co odróżnia oba piętra; każde kandydujące prawo
sprawdzamy najpierw tutaj — jeśli „wyklucza” ten istniejący układ, jest fałszywe.
