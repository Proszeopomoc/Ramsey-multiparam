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

### Wynik z PC (25.12.2026, 01:22–02:42, `uruchom_reguly.ps1`, CaDiCaL 1.5.3)
Wszystkie **85 reguł daje UNSAT**: 0 SAT, 0 nierozstrzygniętych. Wszystko skończyło się w 1 h 20 min z dostępnych 6 h.
- r0, graf sum i+j: UNSAT (w chmurze Glucose nie rozstrzygnął go w 6 min);
- r1–r42, i²+j²+c·ij dla c = 1…42: wszystkie UNSAT;
- r43–r84, (i−j)²+c(i+j) dla c = 1…42: wszystkie UNSAT.
Razem z 6 regułami z chmury: w żadnej z 91 badanych reguł wielomianowych nad F_43 nie da się pokolorować K43 bez jednokolorowej K5.
Status: UNSAT bez certyfikatów DRAT, czyli NIEZWERYFIKOWANE niezależnie. Najbardziej wart certyfikatu jest graf sum (r0).

## Ukryty okrąg: numeracja, przy której graf jest „prawie cykliczny” (25.12.2026)
`uklad.c` (wyżarzanie, 4 starty po 400 000 kroków) szuka numeracji wierzchołków K42,
przy której kolor krawędzi najczęściej zależy tylko od odległości na okręgu.
Liczy krawędzie niezgodne z kolorem większościowym swojej odległości (z 861).
| zbiór | niezgodnych krawędzi |
|---|---|
| 12 losowych G(42, 0,495) | 229–247 |
| wszystkie 328 grafów (5,5,42) | min 88, mediana 185, max 239 |
Grafy ekstremalne mają wyraźnie ukryty układ cykliczny, którego losowe nie mają.
Najlepsze są w ok. 90% zgodne z grafem cyklicznym. W przykładzie z 100 niezgodnościami (`uk2.c`)
odległości 5, 10, 12, 14, 20 i 21 są w pełni zgodne, a niezgodności skupiają się na odległościach 3, 4, 6, 15 i 16.
Odległość 4 dzieli się po połowie (20/42), co sugeruje strukturę dwublokową (np. Z21 × Z2).
Status: heurystyka. Wyniki zależą od losowości, więc minimum jest tylko górnym oszacowaniem.
Następny krok: dokładny test struktur dwublokowych i porównanie z katalogiem.
