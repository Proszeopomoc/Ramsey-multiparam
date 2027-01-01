# Drugie piętro tabeli i próg pełnej krawędzi (Claude, 1.01.2027; pomysł M. Machury: „najpierw liczby, potem garstka”)

1. **Drugie piętro (para wierzchołków, 4 pola tabeli) na (4,5).** Wszystkie tożsamości dla podgrafów do 4 wierzchołków, zakresy krawędzi, stopnie i rozkłady z pełnych list (3,5), (4,4).
   Wynik **negatywny**: wyklucza 28, przepuszcza 27, 26, 25 (`pietro2.py`, `pietro2_listy.py`). Kontrola: prawdziwe grafy (4,5,24) spełniają wszystkie równania dokładnie.
   Pierwsza wersja miała błąd (waga 1/2) i „wykluczała” nawet 24; kontrola go wykryła, tamte wyniki są nieważne.
2. **Czwórki.** Ten sam rachunek na (5,5): M4 >= 1120 przy n=42 i M4 >= 1279,25 (czyli 1280) przy n=43; do wymuszenia pełnych trójkątów z 4M4-3T trzeba tam 2145 (`pelne55.py`).
3. **Pełna krawędź w (4,5,24).** Każdy z 352 366 grafów ma co najmniej 36 czerwonych krawędzi o 4 wspólnych czerwonych sąsiadach (`pelne24.cpp`).
   Więc wierzchołek stopnia 24 w dobrym grafie (5,5) leży w co najmniej 36 pełnych trójkątach. Opiera się na pełności katalogu McKaya–Radziszowskiego.
4. **Próg to 23 albo 24.** Na 22 wierzchołkach istnieje graf (4,5) bez pełnej krawędzi: `kontrprzyklad22.txt`, sprawdzony bez SAT w `sprawdz_kontr22.py`
   (91 krawędzi, stopnie 7–9, najwyżej 3 wspólnych sąsiadów). Moje wcześniejsze przypuszczenie, że 22 jest wymuszone, było więc błędne.
   Na 24 ponowne sprawdzenie bez katalogu (4,5,24): 46 z 46 przypadków NIE (GitHub, run 53208971674), zgodnie z katalogiem.
   23 sprawdza workflow `prog23.yml` (136 przypadków).
5. **Wniosek dla K43** (Lean, `PelnaKrawedz.lean`): przy progu 23 dobre K43 bez pełnego trójkąta ma wszystkie stopnie 20, 21 lub 22 w obu kolorach; przy progu 24: od 19 do 23.
   To nie jest dowód R(5,5)<=43.
