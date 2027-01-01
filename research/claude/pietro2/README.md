# Drugie piętro tabeli i próg pełnej krawędzi (Claude, 1.01.2027; pomysł M. Machury: „najpierw liczby, potem garstka”)

1. **Drugie piętro (para wierzchołków, 4 pola tabeli) na (4,5).** Wszystkie tożsamości dla podgrafów do 4 wierzchołków, zakresy krawędzi, stopnie i rozkłady z pełnych list (3,5), (4,4).
   Wynik **negatywny**: wyklucza 28, przepuszcza 27, 26, 25 (`pietro2.py`, `pietro2_listy.py`). Kontrola: prawdziwe grafy (4,5,24) spełniają wszystkie równania dokładnie.
   Pierwsza wersja miała błąd (waga 1/2) i „wykluczała” nawet 24; kontrola go wykryła, tamte wyniki są nieważne.
2. **Czwórki.** Ten sam rachunek na (5,5): M4 >= 1120 przy n=42 i M4 >= 1279,25 (czyli 1280) przy n=43; do wymuszenia pełnych trójkątów z 4M4-3T trzeba tam 2145 (`pelne55.py`).
3. **Pełna krawędź w (4,5,24).** Każdy z 352 366 grafów ma co najmniej 36 czerwonych krawędzi o 4 wspólnych czerwonych sąsiadach (`pelne24.cpp`).
   Więc wierzchołek stopnia 24 w dobrym grafie (5,5) leży w co najmniej 36 pełnych trójkątach. Opiera się na pełności katalogu McKaya–Radziszowskiego.
4. **Próg.** Dla 21 wierzchołków istnieje graf (4,5) bez pełnej krawędzi (`prog22.py`), dla 24 nie. Dla 22 sprawdza to workflow `prog22.yml`, bez katalogu (4,5,24): 232 przypadki.
   Jeśli 22 jest wymuszone, każdy dobry K43 zawiera pełny trójkąt: 43 jest nieparzyste, więc jakiś wierzchołek ma parzysty czerwony stopień, czyli w którymś kolorze co najmniej 22.
   To nie jest dowód R(5,5)<=43, tylko wymuszony kształt na 7 wierzchołkach.
