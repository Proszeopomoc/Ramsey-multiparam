# Tabele niezmienników (Claude, 1.01.2027)

`niezm45.c`: dla każdego grafu z pliku g6 wiersz `nr e dmin dmax sum_d2 t_red t_blue k4_blue`
(krawędź = czerwona; t = trójkąty; k4_blue = zbiory niezależne rozmiaru 4). Workflow `niezm45`, przebieg 53116131562.

## (4,5,24): 352 366 grafów (kompletny katalog McKaya–Radziszowskiego, uzupełniony przez Angeltveita–McKaya 2017)
- liczba krawędzi e od 116 do 132; rozkład: 116: 9, 117: 90, 118: 806, 119: 4358, 120: 16346, 121: 43457, 122: 79678,
  123: 92504, 124: 67209, 125: 31996, 126: 11485, 127: 3401, 128: 843, 129: 147, 130: 32, 131: 3, 132: 2
  (dwa grafy z e = 132 — zgodnie z McKay–Radziszowski 1997, E(4,5,24) = 132)
- trójkąty czerwone 120..176, niebieskie 264..368, niebieskie K4 138..262
- sha256 pełnej tabeli: c2f07f89732f882c8b369691abe74f8f810ff95c0fe1c16cee46e09f5d8d2221
Kontrole: (4,4,17) Paley: e = 68, t = 68/68; (4,4,16): 2 grafy, e = 60; (4,4,15): 640 grafów, e 50..55 (symetrycznie).

## Wniosek dla K43 (dowód w tekście preprintu)
Tożsamość m = 2 (`tozsamosc2`, Lean) nie może sama wykluczyć żadnego stopnia w K43: zamiana kolorów przeprowadza wierzchołek
stopnia d w wierzchołek stopnia 42 − d i zmienia znak jego wkładu, więc relaksacja liniowa zawsze ma rozwiązanie.
Potrzebne są identyczności wyższych rzędów (m = 3, 4: trójkąty, K4) i dane dla (4,5,n) przy n = 18..24.

## Skan luzów praw z Lean na znanych (5,5,42) (przebiegi 53117724246, 53117918726; 328 grafów = 656 z dopełnieniami, oba kolory)
| prawo (Lean) | granica | maksimum | luz | przypadków z luzem 0 |
|---|---:|---:|---:|---:|
| okno stopni (R(4,5) = 25) | 24 | 22 | 2 | 0 |
| kolumna: A niebieskie do i ∈ B (pokrycie_wierzcholek) | 17 | 13 | 4 | 0 |
| niebieska para w B: wspólni niebiescy w A (pokrycie_para) | 8 | 8 | **0** | 173 348 z 2 628 780 |
| niebieski trójkąt w B: wspólni niebiescy w A (pokrycie_trojkat) | 3 | 3 | **0** | 2 001 784 z 3 032 176 (66%) |
| czerwona para w B: wspólni czerwoni w A (pokrycie_czerwona_para) | 13 | 10 | 3 | 0 |
| czerwony trójkąt w B: wspólni czerwoni w A (pokrycie_czerwony_trojkat) | 4 | 4 | **0** | 9 958 z 4 853 354 |
| niebiescy sąsiedzi i w B (R(5,3) = 14) | 13 | 13 | **0** | 12 144 z 564 816 |
| globalnie: jednobarwna K4 Q, zewnętrzni z dokładnie 1 krawędzią przeciwnego koloru do Q (≤ 4·3) | 12 | 12 | **0** | 132 336 z 758 044 K4 |
Prawa z luzem (okno, kolumna, czerwona para) nie mogą rozdzielić 42 od 43; kandydatami są prawa napięte.
Przejście 42 → 43 dla prawa K4: Σ_{x∈Q} d_R(x) = Σ_a r_a, r_a ≥ 1, więc 2(N − 4) − e1(Q) ≤ Σ d_R(x) ≤ 96:
przy N = 42: 64 ≤ ... ≤ 96, przy N = 43: 66 ≤ ... ≤ 96 — samo nie daje sprzeczności (rozkład r_a w znanych: 1: 27%, 2: 39%, 3: 25%, 4: 9%).

## L* — największa jednoczesna przebudowa przy wierzchołku (hipoteza GPT „L* ≤ 21 w każdym dobrym K42 ⇒ R(5,5) = 43”)
Przebieg 53130523436 (`lstar656.py`, dokładne L*(v) przez SAT, 41 zmiennych na wierzchołek), 328 grafów (= 656 z dopełnieniami).
- rozkład L*(v): 0: 10 169, 1: 3028, 2: 517, 3: 14, 12: 16, 13: 12, 14: 7, 15: 3, 20: 2, 21: 2, 22: 2, 23: 2, 25: 2
- rozkład L*(G): 1: 54, 2: 238, 3: 11, 12: 10, 13: 8, 14: 3, 15: 1, 22: 1, 25: 2
- **hipoteza L* ≤ 21 OBALONA** przez znane grafy nr 41 (v = 13, przebudowa 25 krawędzi, stopień 20 → 21), 255 (v = 10, 22),
  256 (v = 23, 22) w r55_42some.g6 (z dopełnieniami 6 z 656). Sprawdzone niezależnie: przebudowany graf nie ma jednobarwnej K5.
- Te dalekie profile są niezgodne z oryginałem (nie dają K43): wspólne czerwone sąsiedztwo ma czerwone trójkąty i wspólne
  niebieskie ma niebieskie trójkąty — graf 41: 8 wierzchołków / 2 trójkąty po obu stronach; 255: 9/9 i 10/2; 256: 9/9 i 10/4.
Wniosek: poprawna postać to nie „L* ≤ 21”, tylko „w dobrym K41 dwa dobre profile o odległości ≥ 22 są zawsze niezgodne”
(równoważne R(5,5) = 43 na mocy para_D22; zgodne = można dodać oba wierzchołki naraz z krawędzią między nimi).

## Rozkład D(u, v) na znanych (5,5,42) (przebieg 53136676413, `dmax656.py`)
pary czerwone: D od 12 do 26 (D ≥ 22: 45 241 z 140 118 = 32%); pary niebieskie: D od 13 do 26 (D ≥ 22: 71 988 z 142 290 = 51%).
Najbardziej rozdzielone pary (D = 25, 26) mają wspólne sąsiedztwa 6–8 wierzchołków w każdym kolorze.
Wniosek: warunek D ≥ 22 z para_D22 jest w znanych grafach powszechny (przy 42 wierzchołkach ok. 40% par), więc sam
prawie nie zawęża hipotetycznego K43; siłę dawała dopiero hipoteza L* ≤ 21, która jest fałszywa.
„Niezgodność dalekich profili” jest więc praktycznie równie trudna jak R(5,5) = 43.

## Domkniętość 656 na przebudowy jednego wierzchołka (przebieg 53138064610, `domkniecie656.py`, nauty `labelg`)
Dla każdego z 328 grafów (= 656 z dopełnieniami; przebudowy dopełnienia to dopełnienia przebudów) i każdego wierzchołka
wyliczono przez SAT WSZYSTKIE dobre profile X ≠ A_v (bez limitu).
- przebudów razem: 4724; niezależny sprawdzacz (`sprawdz_k5.py`): wszystkie bez jednobarwnej K5
- klas izomorfizmu wśród przebudów: 344; **poza katalogiem 656: 0**  → zbiór 656 jest domknięty na przebudowę wierzchołka
- odległość |X Δ A_v|: 1: 4080, 2: 560, 3: 16, 12: 24, 13: 21, 14: 9, 15: 3, 20: 2, 21: 2, 22: 3, 23: 2, 25: 2
- przyrost jednobarwnych trójkątów przy v, t(v) = e_R(X) + e_B(V − v − X): od −4 do +4
  (−4: 2, −3: 35, −2: 982, −1: 829, 0: 1015, 1: 846, 2: 976, 3: 35, 4: 4)
- sha256: przebudowy.g6 e7ec2af1…c2be, katalog.g6 (kanoniczne postacie 656) c1d51bc2…281f
Zgodność z literaturą: tabela niezmienników (4,5,24) (niebieskie trójkąty 264–368, niebieskie K4 138–262, trójkąty 120–176)
pokrywa się z Tabelą 1 Angeltveita–McKaya (2017).
Status: wynik obliczeniowy (SAT + nauty), jeszcze nie w Lean. NIE jest nowy co do treści: Lieby i McKay (2014, niepubl., wg Angeltveit–McKay 2017) wykazali mocniej, że żaden graf spoza 656 nie ma z nimi wspólnego podgrafu na 37 wierzchołkach; to jawne powtórzenie przypadku 41 wierzchołków.
