# Warstwa „stopień 24” dla hipotetycznego (5,5)-kolorowania K43 — pilot (Claude, 29.12.2026), `pilot.py`

Pomysł: wierzchołek o stopniu czerwonym 24 ma czerwone sąsiedztwo H z pełnego katalogu (4,5,24) (352 366 grafów; pełny, bo
R(4,5) = 25), więc wykluczenie tej warstwy byłoby bezwarunkowe. Dla jednego H instancja SAT ma 585 zmiennych i 465 588 klauzul;
CaDiCaL nie rozstrzygnął jej po 2·10⁶ konfliktów (182 s). Wynik negatywny: bez dodatkowych redukcji (symetria H, wstępna
klasyfikacja niebieskiego sąsiedztwa W jako (5,4)-grafu na 18 wierzchołkach) ta droga jest poza zasięgiem Actions.
Takie sklejanie stoi za R(5,5) ≤ 46 (Angeltveit–McKay); nie sprawdzaliśmy, czy wykluczenie stopnia 24 przy 43 jest już znane.
