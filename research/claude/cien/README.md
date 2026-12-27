# Niezależna kontrola „Wzoru Cienia” (repo machura-ramsey-shadow-formula), 27.12.2026

Δ(G) = min po x ∈ {0,1}^n [#czerwonych K_{s−1} w zbiorze x=1 + #niebieskich K_{t−1} w zbiorze x=0],
czyli najmniejsza liczba jednokolorowych klik, które powstają po dołożeniu jednego wierzchołka do G.
`delta.c` liczy to metodą gałęzi i ograniczeń, niezależnie od kodu w repo cienia.

| katalog | grafów | wynik |
|---|---|---|
| (3,3), C5 | 1 | Δ = 2 |
| (4,4), Paley 17 | 1 | Δ ≥ 12 |
| (3,6), n = 17 | 7 | Δ = 3 (1 graf), Δ = 4 (6 grafów) |
| (3,7), n = 22 | 191 | min Δ = 2; rozkład 2:1, 3:2, 4:20, 5:166, 6:2 |
| (5,5), n = 42 (328 z dokładnością do dopełnienia) | 328 | **min Δ = 2** (grafy nr 42 i 256 w `r55_42some.g6`), wszystkie pozostałe Δ ≥ 3 |

Potwierdza to wartość Δ_{5,5}(42→43) = 2 z repo cienia, **ale tylko dla znanego katalogu 656 grafów**.
Δ ≥ 1 (brak rozszerzenia) to znany wynik McKaya–Radziszowskiego. Δ = 2 jest jego ilościowym doprecyzowaniem.
Wniosek R(5,5) = 43 wymaga, by katalog był pełny. Tego nikt nie udowodnił.
Przy (3,7) też wychodzi min Δ = 2, a tam katalog jest pełny. Wielkość Δ nie mówi więc nic o tym, czy katalog jest pełny.
