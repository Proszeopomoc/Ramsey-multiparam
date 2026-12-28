# Hipotezy: koszt sklejania kryształów i nieparzystość 43 (28.12.2026, pomysł M. Machury)

## Fakt (twierdzenie): ładunek 0 = idealne sklejenie
R(s,t) = R(s−1,t) + R(s,t−1) zachodzi wtedy i tylko wtedy, gdy istnieje graf na R(s−1,t) + R(s,t−1) − 1 wierzchołkach, w którym **każdy** wierzchołek ma czerwone sąsiedztwo ekstremalne dla (s−1,t) i niebieskie ekstremalne dla (s,t−1).
- (3,5): cyrkulant C13(1,5) (jedyny graf (3,5,13)), każdy wierzchołek ma 4 czerwonych sąsiadów bez czerwonej krawędzi (graf (2,5) na 4) i 8 niebieskich tworzących graf (3,4,8). 1 + 4 + 8 = 13, więc ładunek 0.
- (4,4): Paley 17, sąsiedztwa to grafy (3,4,8) i (4,3,8). 1 + 8 + 8 = 17, więc ładunek 0.
- Greenwood–Gleason (udowodnione): gdy oba sąsiednie R są parzyste, idealne sklejenie wymagałoby grafu regularnego stopnia nieparzystego na nieparzystej liczbie wierzchołków, a tego zabrania lemat o uściskach dłoni. Stąd ładunek ≥ 1.
  To jest **udowodniony przykład** mechanizmu „struktury nie da się zbudować na nieparzystej liczbie wierzchołków”.

## H5: koszt sklejania kryształów
Ładunek mierzy stratę na styku zamarzniętych struktur sąsiadów. Jest duży, gdy sąsiedzi są sztywni (jeden graf ekstremalny), a mały, gdy są elastyczni (wiele grafów).
Dane (ładunek względny): (4,5) 0,22 przy dwóch pojedynczych kryształach (C13(1,5) i Paley 17); (3,10) 0,11–0,13 przy pojedynczym (3,9); (3,6) 0,10 przy pojedynczym (3,5); (3,7) 0,08 przy 7 grafach; (3,9) 0,03 przy 477 142 grafach.
Wyjątki: (3,5) i (4,4) mają ładunek 0 przy małych sąsiadach (3 grafy). Tam sklejenie jest idealne, bo C13(1,5) i Paley 17 są wierzchołkowo przechodnie i mają sąsiedztwa dokładnie ekstremalne (sprawdzone obliczeniowo dla każdego wierzchołka).
**Napięcie:** sąsiedzi (5,5) to 352 366 grafów (4,5), czyli są elastyczni jak przy (3,9), a mimo to ładunek (5,5) ≥ 4 (udowodnione, bo R ≤ 46). (5,5) traci na styku więcej, niż wynika z H5.

## H6: przeskok 42 → 43 przez nieparzystość (brak struktury antypodalnej)
Grafy (5,5,42) opierają się na strukturze antypodalnej: 116 ma inwolucję bez punktów stałych, a zarodki „częściowego zegara” mają czystą odległość 21 w 28 z 32 przypadków.
Test (28.12): w najlepszych ułożeniach na okręgu cięciwy antypodalne (d = 21) są czyste w 33% grafów z symetrią i w **34% grafów bez symetrii**. Średnia zgodność to 0,884 i 0,877, przy ogólnej zgodności zegara ok. 0,82.
Struktura antypodalna jest więc obecna także w grafach bez symetrii, w przybliżonej postaci.
Przy 43 wierzchołkach nie ma cięciw antypodalnych ani inwolucji bez punktu stałego.
**H6:** każdy graf (5,5) na granicy potrzebuje (przybliżonej) struktury antypodalnej, a na nieparzystej liczbie wierzchołków nie da się jej zbudować. Stąd R(5,5) = 43, analogicznie do mechanizmu parzystości Greenwooda–Gleasona.
Do sprawdzenia: (a) czy w rodzinach rozwiązanych z nieparzystym R−1 (np. (3,5): 13, (4,4): 17) jest odpowiednik „tego, czego brakuje przy R”; (b) wersja ilościowa: ile punktów kosztuje brak antypodów.
Zastrzeżenie: C13(1,5) i Paley 17 mają nieparzystą liczbę wierzchołków i są ekstremalne, więc nieparzystość sama w sobie nie przeszkadza. H6 dotyczy tylko rodzin, których grafy ekstremalne opierają się na antypodach.
