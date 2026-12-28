# Wartościowości i dwa mechanizmy zamarzania

Claude, 28.12.2026. Przebieg GitHub Actions 52329609148 (`walencje.yml`), pełny wynik w `wyniki_52329609148.txt`.

## Słownik

* wierzchołek = atom, czerwona krawędź = wiązanie, czerwony stopień = **wartościowość**;
* okno Greenwooda–Gleasona przy n wierzchołkach: czerwony stopień ∈ [n − b, a − 1], a = R(s−1,t), b = R(s,t−1);
  szerokość okna minus 1 to **luz** w = a + b − 1 − n; przy n = R − 1 luz równa się ładunkowi c(s,t);
* **wolna wartościowość** atomu: ile jeszcze krawędzi danego koloru może mieć bez wyjścia z okna.

Fakt (wprost z okna): krawędź może być miękka tylko wtedy, gdy oba jej końce mają wolną wartościowość w kolorze,
na który zmieniamy. Każda zamrożona krawędź jest więc zamrożona albo przez **nasycenie** (któryś koniec nie ma
wolnej wartościowości), albo przez **frustrację** (wartościowość pozwala, ale powstaje zakazana klika).

## Wyniki (kolorowania brzegowe, wszystkie krawędzie wszystkich grafów)

| Rodzina, n | luz | zajęte stopnie (okno) | miękkie | nasycenie | frustracja |
|---|---|---|---|---|---|
| (5,2), 4 (K4) | 0 | 3 (3) | 0% | 100% | 0% |
| (3,3), 5 (C5) | 0 | 2 (2) | 0% | 100% | 0% |
| (3,5), 13 | 0 | 4 (4) | 0% | 100% | 0% |
| (4,4), 17 | 0 | 8 (8) | 0% | 100% | 0% |
| (4,4), 16 | 1 | 7–8 (7–8) | 0% | 73% | 27% |
| (4,4), 15 | 2 | 6–8 (6–8) | 6,8% | 39% | 55% |
| (3,4), 8 | 1 | 2–3 (2–3) | 13% | 67% | 20% |
| (3,6), 17 | 2 | 4–5 (3–5) | 2,7% | 67% | 30% |
| (3,7), 22 | 2 | 4–6 (4–6) | 2,8% | 68% | 29% |
| (3,8), 27 | 3 | 4–7 (4–7) | 1,9% | 69% | 29% |
| (3,9), 35 | 1 | 8 (7–8) | 0% | 76% | 24% |
| (4,5), 24 | 7 | 6–13 (6–13) | 3,2% | 0,02% | 96,8% |
| (4,6), 35* | 7 | 11–16 (10–17) | 0,7% | 0% | 99,3% |
| (5,5), 42* | 7 (jeśli R = 43) | 19–22 (17–24) | 0,7% | 0% | 99,3% |

\* katalog może być niepełny.

## Odczyt

1. **Trzy fazy.** Przy luzie 0 zamrożenie jest w 100% przez nasycenie (to twierdzenie z `ZeroLadunek.lean`).
   Rodziny (3,t) i (4,4) blisko brzegu: około 2/3 przez nasycenie i 1/3 przez frustrację; atomy siedzą przy górnej
   granicy wartościowości (np. (3,8): 74% atomów ma stopień 7 = maksimum). Rodziny (4,5), (4,6), (5,5): prawie 100%
   przez frustrację; wartościowość jest wolna, a zamraża wyłącznie geometria klik.
2. **(5,5,42) nie jest kryształem nasyconym.** Każdy atom ma wolną wartościowość co najmniej 2 w obu kolorach
   (stopnie 19–22 przy oknie 17–24), a mimo to 99,3% krawędzi jest zamrożonych. To zamrożenie typu szkła lub
   zakleszczenia (jamming), nie typu kryształu.
3. (4,5,24) wypełnia całe okno (stopnie 6–13), (5,5,42) tylko jego środek: luz jest, ale nie jest wykorzystany.
