# Symetrie hipotetycznego kolorowania (5,5) na 43 wierzchołkach

Autor: Claude, 22.12.2026. `sym55.py s t n p k`: czy istnieje kolorowanie bez jednobarwnej K_s / K_t na n wierzchołkach, zachowane przez permutację rzędu p (p pierwsze) o k cyklach długości p i n − pk punktach stałych. Zmienne to orbity krawędzi. CaDiCaL 1.5.3 (pysat); dowody UNSAT sprawdzone przez CaDiCaL 3.1.1 + drat-trim (`drat43.txt`).

## Kalibracja (wynik znany z teorii lub pełnego katalogu)

| Przypadek | Oczekiwane | Wynik |
|---|---|---|
| (3,7,22), p = 11, k = 2 | graf 188 | SAT |
| (3,7,22), p = 7, k = 3 | brak w katalogu | UNSAT |
| (4,4,17) Paley, p = 2, k = 8 (1 punkt stały) | x ↦ −x | SAT |
| (4,4,17), p = 3, k = 5 | 3 ∤ 136 = \|Aut\| | UNSAT |
| (4,4,17), p = 17 | cyrkulant | SAT |
| (3,5,13), p = 13 / p = 3, k = 4 | cyrkulant / 3 ∤ 52 | SAT / UNSAT |
| (5,5,41), p = 41 | cyrkulant 41 | SAT |
| (5,5,43), p = 43 | brak cyrkulantu (§30) | UNSAT |

## Wynik dla n = 43 (`wyniki43.jsonl`)

| p | k | punkty stałe | Wynik |
|---|---|---|---|
| 41, 37, 31, 29, 23 | 1 | 2, 6, 12, 14, 20 | UNSAT, DRAT |
| 19 | 1, 2 | 24, 5 | UNSAT, DRAT |
| 17 | 1, 2 | 26, 9 | UNSAT, DRAT |
| 13 | 2, 3 | 17, 4 | UNSAT, DRAT |
| 13 | 1 | 30 | brak wyniku po 600 s |
| 11 | 2, 3 | 21, 10 | UNSAT, DRAT |
| 11 | 1 | 32 | UNSAT (506 s, jeden solwer, bez DRAT) |
| 7 | 2, 3, 4 | 29, 22, 15 | UNSAT, DRAT |
| 7 | 1, 5, 6 | 36, 8, 1 | brak wyniku (600 / 300 / 300 s) |
| 5 | 6, 7, 8 | 13, 8, 3 | brak wyniku po 300 s; k = 1–5 nie liczone |
| 3 | 14 | 1 | brak wyniku po 300 s; k = 1–13 nie liczone |
| 2 | — | — | nie liczone |

**Wniosek (przy poprawności kodowania i solwera):** żadne kolorowanie (5,5) na 43 wierzchołkach nie ma automorfizmu rzędu pierwszego p ≥ 17, więc |Aut| nie dzieli się przez żadną liczbę pierwszą ≥ 17. Także p = 11 jest wykluczone (k = 1 bez certyfikatu), a dla 13 i 7 zostają typy z tabeli. Otwarte: 13, 7 (częściowo), 5, 3, 2.

Nie znaleziono w literaturze wyniku o automorfizmach hipotetycznego grafu (5,5,43) poza grafami wierzchołkowo przechodnimi. To wynik obliczeniowy bez formalizacji w Lean; przy publikacji trzeba go niezależnie powtórzyć.
