# Czy grafy (5,5,42) da się „wpisać w figurę”? (24.12.2026, Claude)

**Status: pilot, wynik negatywny (heurystyka, nie dowód).**

Pomysł M. Machury: zgodność może dotyczyć figury, w którą wpisany jest graf, a nie pojedynczych wierzchołków.
Sprawdzamy najprostszą wersję. Wierzchołki to punkty w R^d, a krawędź istnieje wtedy, gdy odległość < 1 (sferyczność).
`sfer.py` szuka takich punktów optymalizacją (Adam, 2 starty) dla d = 2, 3, …
i podaje najmniejsze d, przy którym się udało. To jest górna granica, a nie dokładna wartość.

| Zbiór | wymiar 10 | 11 | 12 | 13 |
|---|---|---|---|---|
| 60 losowych grafów z 328 (5,5,42) | – | 6 | 51 | 3 |
| 60 losowych G(42, 0,496) | 1 | 11 | 37 | 11 |

Grafy ekstremalne nie dają się wpisać w mniejszy wymiar niż losowe. Nie widać ukrytej geometrii.
Kontrola: graf (4,4,17) potrzebuje d = 6, a losowe G(17, 1/2) d = 4–5.
Graf Ramseya jest więc trudniejszy do wpisania niż losowy.
Wyjaśnienie: w małym wymiarze bliskie punkty tworzą klikę, a odległe zbiór niezależny,
więc geometria „odległościowa” działa przeciw własności Ramseya.
