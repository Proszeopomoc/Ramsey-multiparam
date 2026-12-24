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

## Reguły niegeometryczne: wielomiany nad F_43 (25.12.2026)
Kolor krawędzi {i,j} zależy tylko od g(i,j) mod 43. Dla każdego g jest to SAT na 43 zmiennych (`reguly43.py`).
| reguła g | wynik |
|---|---|
| (i−j)², czyli cyrkulant | UNSAT (zgodne z wcześniejszym przeszukaniem) |
| i·j | UNSAT |
| i²+j² | UNSAT |
| i³+j³ | UNSAT |
| (i+j)(i−j)² | UNSAT |
| ij(i+j) | UNSAT |
| i+j („graf sum”) | nierozstrzygnięte (Glucose, 200 000 konfliktów, 6 min) |
Rodziny i²+j²+c·ij i (i−j)²+c(i+j) dla c = 1…42 nie zostały policzone, bo proces przerwał restart.
Status: UNSAT bez certyfikatu DRAT, czyli NIEZWERYFIKOWANE niezależnie.
