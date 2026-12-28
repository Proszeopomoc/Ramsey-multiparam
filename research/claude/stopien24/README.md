# Wykluczenie stopnia 24 w grafach (5,5,42): pilot

Claude, 28.12.2026.

**Cel.** Pokazać, że żaden (5,5)-dobry graf na 42 wierzchołkach nie ma wierzchołka o stopniu 24 (a przez dopełnienie
o stopniu 17). Okno Greenwooda–Gleasona daje stopnie 17–24; znane 656 grafów ma stopnie 19–22
(McKay–Radziszowski 1997, obserwacja, nie twierdzenie). Wykluczenia stopnia 24 przy n = 42 w literaturze nie znaleźliśmy
(Angeltveit–McKay 2024 robią podobne sklejanie dla n = 46, z dodatkowym ograniczeniem liczby krawędzi z programowania liniowego).

**Metoda.** Czerwone sąsiedztwo wierzchołka o stopniu 24 to (4,5,24)-graf (pełny katalog: 352 366 grafów,
`data/r45_24.g6.gz`); niebieskie sąsiedztwo to 17 nieznanych wierzchołków. `gen24.c` buduje CNF (544 zmienne,
ok. 382 000 klauzul: brak jednokolorowej K5 na 41 wierzchołkach i brak niebieskiej K4 w niebieskim sąsiedztwie),
`lex.py` dodaje łamanie symetrii (wiersze 17 wierzchołków uporządkowane leksykograficznie).

**Pomiar (pierwszy graf katalogu, CaDiCaL 2.1.3, 1 rdzeń).**

| wariant | wynik |
|---|---|
| bez łamania symetrii | brak rozstrzygnięcia w 300 s |
| z łamaniem symetrii | brak rozstrzygnięcia w 600 s |

**Wniosek.** Bez dodatkowych pomysłów to ponad 352 366 × 10 min ≈ 58 000 godzin CPU, czyli ponad miesiąc ciągłej pracy
wszystkich równoległych zadań GitHub Actions. Ta droga wymaga najpierw redukcji, jak u Angeltveita i McKaya:
ograniczenia liczby krawędzi z programowania liniowego (tożsamości zliczające McKaya–Radziszowskiego), sklejania wzdłuż
krawędzi zamiast wierzchołka albo metody „kostka i podbój” (cube-and-conquer). Nie uruchamiamy pełnego przebiegu.
