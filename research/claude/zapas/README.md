# Zapas tożsamości „excess” dla K43 (Claude, 29.12.2026)

**Pytanie.** Czy sama arytmetyka (Goodman + liczenie trójkątów w sąsiedztwach + granice liczby krawędzi grafów (4,5))
daje sprzeczność dla hipotetycznego (5,5)-dobrego kolorowania K_n? Jak daleko od sprzeczności jest n = 43?

**Tożsamość** (to jest „excess(F) = 0” z Angeltveit–McKay, arXiv:2409.15709, i starsze McKay–Radziszowski — nie nasza):
sum_v [ e_R(N_R(v)) + e_B(N_B(v)) + 1.5·d_v(n−1−d_v) ] = 3·C(n,3). Sąsiedztwa są grafami (4,5), więc każdy składnik
leży w [e(4,5,d)+e(4,5,n−1−d), E(4,5,d)+E(4,5,n−1−d)] + 1.5·d(n−1−d).

**Wynik (udowodniony, prosty rachunek, `zapas.py`).** Prawdziwe e(4,5,r), E(4,5,r) leżą w przedziałach z literatury
(McKay–Radziszowski 1995, Tab. 3; r = 24 z pełnego katalogu: 116..132; E(4,5,22)=114, E(4,5,23)=122 z AM 2024).
Nawet przy najwęższych możliwych wartościach (`granice_pesymistyczne.txt`) zapas jest dodatni:

| n | zapas górny (najmniej korzystny) | na wierzchołek |
|---|---|---|
| 43 | 623.5 | 14.5 |
| 44 | 484 | 11.0 |
| 45 | 360 | 8.0 |
| 46 | 230 | 5.0 |
| 47 | 141 | 3.0 |
| 48 | 48 | 1.0 |

**Wniosek:** ta tożsamość sama nigdy nie wykluczy n ≤ 48 (zgodne z historią: R ≤ 49 i dalej wymagały przeszukań).
Przy 43 brakujące ogniwo musiałoby „zabrać” średnio co najmniej ~14.5 na wierzchołek — to miara, jak dużo mocniejszy
musi być każdy nowy lemat pośredni. Zapas maleje z n niemal liniowo i zeruje się około 49.

**Weryfikacja granic na Actions** (`krawedzie45.py`, workflow `zapas`): SAT liczy e(4,5,r), E(4,5,r) dla r = 13..24;
lokalnie r = 10, 12 dokładne, r = 14 zgodne z literaturą (22, 60). Wyniki dopiszemy po zakończeniu.

## Hipoteza 15 (M. Machura, 29.12.2026) — kalibracja na (5,5,42), `hipoteza15.py`
δ(v) = [E(4,5,d)+E(4,5,n−1−d)] − [e_R(N_R(v)) + e_B(N_B(v))] (E = dolne granice maksimum, jak w tabeli pesymistycznej).
Przy 43 tożsamość dopuszcza średnie δ co najwyżej 14.5. Znane (5,5,42): średnie δ grafów 15.48–16.43 (wszystkie 328),
pojedyncze wierzchołki δ od 11 do 22 (najmniejsze δ w grafie: 11–14).
**Uwaga uczciwa:** średnie δ nie jest swobodną obserwablą — tożsamość wyznacza je z ciągu stopni; „średnie δ ≥ 15 przy 43”
jest więc równoważne nieistnieniu (przeformułowanie). Wersja lokalna „każdy wierzchołek δ ≥ 15” jest fałszywa już przy 42
(min 11). Treść miałby dopiero lemat lokalny, prawdziwy przy 42 i dający średnio > 14.5 przy 43 — np. dolna granica δ
wynikająca z tego, że sąsiedztwo musi siedzieć w większym dobrym grafie. Otwarte.
