# Drugie piętro tabeli i próg pełnej krawędzi (Claude, 1.01.2027; pomysł M. Machury: „najpierw liczby, potem garstka”)

1. **Drugie piętro (para wierzchołków, 4 pola tabeli) na (4,5).** Wszystkie tożsamości dla podgrafów do 4 wierzchołków, zakresy krawędzi, stopnie i rozkłady z pełnych list (3,5), (4,4).
   Wynik **negatywny**: wyklucza 28, przepuszcza 27, 26, 25 (`pietro2.py`, `pietro2_listy.py`). Kontrola: prawdziwe grafy (4,5,24) spełniają wszystkie równania dokładnie.
   Pierwsza wersja miała błąd (waga 1/2) i „wykluczała” nawet 24; kontrola go wykryła, tamte wyniki są nieważne.
2. **Czwórki.** Ten sam rachunek na (5,5): M4 >= 1120 przy n=42 i M4 >= 1279,25 (czyli 1280) przy n=43; do wymuszenia pełnych trójkątów z 4M4-3T trzeba tam 2145 (`pelne55.py`).
3. **Pełna krawędź w (4,5,24).** Każdy z 352 366 grafów ma co najmniej 36 czerwonych krawędzi o 4 wspólnych czerwonych sąsiadach (`pelne24.cpp`).
   Więc wierzchołek stopnia 24 w dobrym grafie (5,5) leży w co najmniej 36 pełnych trójkątach. Opiera się na pełności katalogu McKaya–Radziszowskiego.
4. **Próg wynosi dokładnie 23** (obliczeniowo). Na 22 wierzchołkach istnieje graf (4,5) bez pełnej krawędzi: `kontrprzyklad22.txt`, sprawdzony bez SAT w `sprawdz_kontr22.py`.
   Na 23: 136 z 136 przypadków NIE (GitHub, run 53211005532, `wynik_prog23.txt`). Na 24: 46 z 46 NIE (run 53208971674), zgodnie z katalogiem.
   Zastrzeżenie: jeden solver (CaDiCaL), bez certyfikatów dowodu; listy (3,5,d) o stopniach <= 3 są pełne.
5. **Wniosek dla K43** (Lean: `PelnaKrawedz.lean`; próg 23 jest tam założeniem): dobre K43 bez pełnego trójkąta ma wszystkie stopnie 20, 21 lub 22 w obu kolorach. To nie jest dowód R(5,5)<=43.
6. **Nazwa w literaturze:** pełna krawędź to książka B4 (4 trójkąty na wspólnej krawędzi). Próg to liczba Ramseya dla zakazu {K4, B4} w czerwonym i K5 w niebieskim, krewna R(B4,K5). Znane: R(B3,K5)=20 (przegląd Radziszowskiego). Wartości 23 nie znaleźliśmy w krótkim przeszukaniu.
