# Tabele niezmienników (Claude, 1.01.2027)

`niezm45.c`: dla każdego grafu z pliku g6 wiersz `nr e dmin dmax sum_d2 t_red t_blue k4_blue`
(krawędź = czerwona; t = trójkąty; k4_blue = zbiory niezależne rozmiaru 4). Workflow `niezm45`, przebieg 53116131562.

## (4,5,24): 352 366 grafów (kompletny katalog McKaya–Radziszowskiego, uzupełniony przez Angeltveita–McKaya 2017)
- liczba krawędzi e od 116 do 132; rozkład: 116: 9, 117: 90, 118: 806, 119: 4358, 120: 16346, 121: 43457, 122: 79678,
  123: 92504, 124: 67209, 125: 31996, 126: 11485, 127: 3401, 128: 843, 129: 147, 130: 32, 131: 3, 132: 2
  (dwa grafy z e = 132 — zgodnie z McKay–Radziszowski 1997, E(4,5,24) = 132)
- trójkąty czerwone 120..176, niebieskie 264..368, niebieskie K4 138..262
- sha256 pełnej tabeli: c2f07f89732f882c8b369691abe74f8f810ff95c0fe1c16cee46e09f5d8d2221
Kontrole: (4,4,17) Paley: e = 68, t = 68/68; (4,4,16): 2 grafy, e = 60; (4,4,15): 640 grafów, e 50..55 (symetrycznie).

## Wniosek dla K43 (dowód w tekście preprintu)
Tożsamość m = 2 (`tozsamosc2`, Lean) nie może sama wykluczyć żadnego stopnia w K43: zamiana kolorów przeprowadza wierzchołek
stopnia d w wierzchołek stopnia 42 − d i zmienia znak jego wkładu, więc relaksacja liniowa zawsze ma rozwiązanie.
Potrzebne są identyczności wyższych rzędów (m = 3, 4: trójkąty, K4) i dane dla (4,5,n) przy n = 18..24.
