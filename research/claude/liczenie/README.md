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

## Wymuszone cechy: liczenie krawędzi w sąsiedztwach dla n = 43…49 (27.12.2026, `wymuszone43.py`)
Tożsamość Angeltveita–McKaya (arXiv:2409.15709, wzór 1.2): Σ_v [e(F_v⁻) − e(F_v⁺) − ½·d(v)(n − 2d(v))] = 0.
Sprawdzona na grafie (5,5,42): suma = 0,0.
Dla F ∈ R(5,5,n) mamy F_v⁺ ∈ R(4,5,d), a dopełnienie F_v⁻ ∈ R(4,5,n−1−d). Stąd e(G_v)+e(G'_v) = C(n−1−d,2) − ½d(n−2d) musi leżeć w [e(4,5,d)+e(4,5,k), E(4,5,d)+E(4,5,k)].
Granice: e(4,5,m) z McKay–Radziszowski (LP), e(4,5,24) = 116 z pełnego katalogu (policzone tu), E(4,5,21..24) = 107, 114, 122, 132 (Angeltveit–McKay).
Wynik (`wymuszone43.txt`): samo liczenie krawędzi dopuszcza każde n od 43 do 49. Przy n = 49 jest dokładnie na granicy: 24-regularny, E = 132.
**Wniosek dla 43:** dla d = 21 potrzeba e+e' = 199,5. Górna granica 214 pochodzi z dokładnego E(4,5,21) = 107. Znane są grafy (4,5,21) z ≤ 83 krawędziami, więc dolna granica nie przekroczy 166.
Żadne doprecyzowanie e(4,5,m) ani E(4,5,m) nie zrobi z samego liczenia krawędzi dowodu dla 43.
Wcześniejszy „margines 1,3%” był liczony z sąsiedztw w znanych grafach, a nie z wartości wymuszonych, więc był złudny. Potrzebne są mocniejsze cechy: K4, trójkąty w sąsiedztwach, sklejanie.
