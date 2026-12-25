# Test „wzoru liczącego” na rodzinie (5,5,42) (25.12.2026, Claude)

Pomysł M. Machury: skoro wiemy, co chcemy wyprowadzić, sprawdźmy kandydatów na nierówności na grafach (5,5,42).

## Dane (328 grafów, `inw.c`, `sas.c`)
- Czerwony stopień każdego wierzchołka wynosi 19–22 w **każdym** grafie (min = 19, max = 22 we wszystkich 328).
- Jednokolorowe trójkąty: 2666–2676. Granica Goodmana dla n = 42 to n(n−1)(n−5)/24 = 2654, więc nadwyżka wynosi tylko 12–22 (≤ 0,8%).
- Krawędzie w czerwonym sąsiedztwie stopnia d, czyli grafie (4,5,d), według stopnia:
  d = 19: 81–90, d = 20: 88–96, d = 21: 91–101, d = 22: 101–108. Katalog (4,5,24) ma 116–132 krawędzi.

## Test przy 43 (metoda McKaya–Radziszowskiego)
Trójkąty przez v: e(czerwone sąsiedztwo) + e(niebieskie sąsiedztwo) ≤ E(d) + E(42−d),
gdzie E(m) to największa liczba krawędzi grafu (4,5,m). Suma po v daje 3T.
Goodman przy 43 wymaga T ≥ 2860, czyli średnio ≥ 199,5 na wierzchołek.
Nawet z wartościami E zaniżonymi do maksimów z danych (E(21) ≥ 101) mamy E(21) + E(21) ≥ 202 > 199,5, więc nie ma sprzeczności.
**Wniosek:** samo liczenie trójkątów nie daje R(5,5) ≤ 43, co zgadza się z literaturą (ta metoda dała 49).
Zapas jest jednak mały: około 1,3%. Każdy nowy, dokładniejszy lemat o grafach (4,5,21) lub (4,5,20) trafia więc w czułe miejsce.
Status: obserwacja z danych, nie twierdzenie.
