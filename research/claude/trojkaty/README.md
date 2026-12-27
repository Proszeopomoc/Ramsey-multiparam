# Od K1 do K5: co się dzieje na każdym poziomie (27.12.2026, `kk.c`)

Dane: 328 grafów (5,5,42) i pełny katalog (4,5,24), 352 366 grafów.
Sprawdzone tożsamości (graf 1): Σ_v e(N_v) = 3·#K3 (8019 = 8019) i Σ_v t(N_v) = 4·#K4 (9252 = 9252).

| poziom | grafy (5,5,42): gęstość jednokolorowych | losowo 2^(1−C(k,2)) | wymuszone przy n = 43 |
|---|---|---|---|
| K1 | stopnie 19–22 | – | stopień ∈ [18, 24], bo R(4,5) = 25 |
| K2 | krawędzie w sąsiedztwach 81–108 | – | samo liczenie krawędzi nie wyklucza 43 (udowodnione, `liczenie/`) |
| K3 | 0,2322–0,2331 (2666–2676) | 0,25 | Goodman: minimum 2654 przy n = 42; grafy są 0,5% nad minimum |
| K4 | **0,0205–0,0208** (2297–2331) | 0,0312 | brak dokładnej dolnej granicy dla skończonego n = 43 |
| K5 | 0 | 0,0020 | 0 z definicji |

Trójkąty w czerwonym sąsiedztwie (= K4 przez dany wierzchołek), w grafach (5,5,42): stopień 19: 82–110, 20: 92–118, 21: 92–124, 22: 106–134.
Pełny katalog (4,5,24): trójkąty 120–176, niebieskie K4 138–262. Zgadza się z tabelą 1 w arXiv:1703.08768.

Zjawisko na poziomie K4: grafy (5,5,42) mają tylko około 2/3 jednokolorowych K4 grafu losowego.
To mniej niż asymptotyczne minimum (około 0,03 według flag algebr). Gęstość minimalna rośnie z n, więc na skończonym n może być niższa.
Droga dowodu na tym poziomie: (a) dolna granica liczby jednokolorowych K4 dla dokładnie n = 43, czyli skończona krotność Ramseya, np. flagami/SDP jak u Lidický'ego–Pfendera; (b) górna granica z braku K5: #K4 = ¼ Σ_v [t(N_v⁺) + t(N_v⁻)] ≤ ¼ Σ_v [T(4,5,d) + T(4,5,42−d)], gdzie T to maksimum trójkątów.
Sprzeczność (a) > (b) dałaby R(5,5) ≤ 43. Nie wiadomo, czy te granice są dość mocne. Do (b) potrzeba T(4,5,d) dla d = 18…23, które nie są znane dokładnie.

## Test poziomu K4 przy n = 43: rozstrzygnięty negatywnie (bez SDP)
Argument wymagałby: min #jednokolorowych K4 w kolorowaniu K43 > ¼ Σ_v [T(4,5,d_v) + T(4,5,42−d_v)] dla **każdego** dopuszczalnego ciągu stopni.
1. **Górne oszacowanie minimum** (`u43.py`): graf (5,5,42) nr 42 (2318 jednokolorowych K4) plus 43. wierzchołek o kolorach dobranych lokalnym przeszukiwaniem (233 nowe K4) daje kolorowanie K43 z **2551** jednokolorowymi K4. Zatem min ≤ 2551.
2. **Dolne oszacowanie prawej strony:** sąsiedztwa w grafach (5,5,42) to prawdziwe grafy (4,5,d), więc T(4,5,20) ≥ 118, T(4,5,21) ≥ 124 i T(4,5,22) ≥ 134. Dla ciągu stopni z 42 wierzchołkami stopnia 21 i jednym stopnia 22 (suma parzysta) prawa strona ≥ ¼·(42·248 + 252) = **2667**.
Ponieważ 2551 < 2667, porównanie liczby K4 nie wykluczy 43, nawet przy dokładnych wartościach T i dokładnym SDP. Ten poziom jest zamknięty, podobnie jak poziom krawędzi.

## Ten sam test dla n = 44…49 (czy da się wykluczyć grafy na 44, 45, 46?)
Dane wejściowe:
- U(n): kolorowanie K_n z małą liczbą jednokolorowych K4, znalezione wyżarzaniem (`sa4.c`). To górne oszacowanie minimum.
- T(4,5,d), dolne oszacowania: 19: 110, 20: 118, 21: 124 (sąsiedztwa w grafach (5,5,42)), 22: 136, 23: 154 (usuwanie wierzchołków z grafów (4,5,24), `del.c`), 24: **176 dokładnie** (pełny katalog).
Prawa strona: ¼·n·max[T(d)+T(n−1−d)] dla ciągu stopni z dozwolonymi d. Test zawodzi na pewno, gdy U(n) ≤ prawa strona.
| n | U(n) | prawa strona ≥ | wynik |
|---|---|---|---|
| 43 | 2387 | 2667 | nie wyklucza |
| 44 | 2650 | 3146 | nie wyklucza |
| 45 | 2919 | 3308 | nie wyklucza |
| 46 | 3254 | 3450 | nie wyklucza |
| 47 | 3622 | 3666 | nie wyklucza |
| 48 | 3889 | 3960 | nie wyklucza |
| 49 | 4376 | = 4312 (dokładnie: tylko d = 24) | nierozstrzygnięte; wykluczyłby 49 tylko, gdyby min K4 przy 49 przekraczało 4312 |
Poziom K4 sięga najwyżej do 49, czyli do granicy znanej od 1995 r. Grafów na 44–46 nie wykluczy. Poziom 46 wymaga sklejania (Angeltveit–McKay).
