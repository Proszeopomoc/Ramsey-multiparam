# Szczebel 3: wierzchołki stopnia 24 (i 17) w grafie (5,5,42) (25.12.2026, Claude)

W grafie (5,5,42) czerwone sąsiedztwo wierzchołka o czerwonym stopniu d jest grafem (4,5,d), a niebieskie grafem (5,4,41−d).
Ponieważ R(4,5) = 25, mamy 17 ≤ d ≤ 24. Znane grafy z katalogu mają stopnie 19–22.
Cel: wykluczyć d = 24 (a przez zamianę kolorów także d = 17).

## Katalog (4,5,24)
Plik `r45_24.g6` ze strony B. McKaya, pobrany przez M. Machurę 19.12.2026. Ma 352 366 grafów, SHA-256 83ca4028f206b2fa….
Nie jest dołączony do repo (17 MB).
`spr45.c`: każdy z 352 366 grafów ma 24 wierzchołki, nie ma K4 ani zbioru niezależnego rozmiaru 5 (sprawdzone).
Kompletność katalogu pochodzi z literatury (McKay–Radziszowski, dowód R(4,5) = 25).

## Sklejanie (`sklej24.c`)
Dla grafu H z katalogu: w, N = 24 wierzchołki (czerwony graf H), M = 17 wierzchołków.
Niewiadome to 544 krawędzie (M–M i N–M), a CNF ma 382 007 klauzul.
**Pomiar:** CaDiCaL nie rozstrzygnął pierwszego przypadku w 500 s.
Przy 352 366 przypadkach naiwne sklejanie jest więc poza zasięgiem: ponad 5 lat obliczeń na przypadek ≥ 500 s.
Potrzebne usprawnienia: ograniczenia stopni dla wierzchołków N i M (17–24),
łamanie symetrii przez grupę automorfizmów H, sklejanie z katalogiem (4,5,17) po stronie M
albo argument liczący (programowanie liniowe w stylu Angeltveit–McKay). Status: OTWARTE.
