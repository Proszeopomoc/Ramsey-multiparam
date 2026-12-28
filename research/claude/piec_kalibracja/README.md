# Pięciokąty w grafach (5,5,42): kalibracja

Claude, 28.12.2026. Narzędzie `pent.c`, wynik `wyniki_lokalne.txt` (powtarzany przez workflow `piec.yml`).

Indukowany pięciokąt = 5 wierzchołków, których czerwony graf to cykl C5 (czyli kolorowanie brzegowe dla R(3,3),
„kryształ” o zerowym ładunku).

| wielkość | wynik na 328 klasach |
|---|---|
| liczba indukowanych pięciokątów w grafie | 15 682 – 16 232 |
| oczekiwana w losowym grafie o gęstości 1/2 | C(42,5) · 12/1024 ≈ 9 970 |
| maksymalnie rozłącznych | 8 w każdym grafie (40 z 42 wierzchołków) |
| wymuszone przez teorię przy 43 (`four_pentagons`) | 4 |
| różne szkielety 4 pięciokątów (po jednym z grafu) | 149 klas izomorfizmu |

Wzory podłączenia wierzchołka spoza pięciokąta (zbiór czerwonych sąsiadów w pięciokącie, z dokładnością do symetrii
cyklu): k0 2,6%, k1 16,9%, k2 sąsiednie 13,3%, k2 niesąsiednie 18,3%, k3 (brak dwóch sąsiednich) 20,2%,
k3 (brak dwóch niesąsiednich) 10,8%, k4 15,2%, k5 2,8%. Występują wszystkie typy.

Odczyt: znane grafy są o ok. 60% bogatsze w pięciokąty niż losowe i mają ich dwa razy więcej rozłącznych, niż wymusza
teoria. Szkielety są bardzo różnorodne, więc pełne wyliczenie szkieletów jest raczej poza zasięgiem; pięciokąty mogą
za to służyć jako więzy w SAT. Pilot (`szkielet.c`): przy szkielecie wyciętym ze znanego grafu CaDiCaL nie rozstrzygnął
ani n = 42, ani n = 43 w 240 s; dłuższy pilot na Actions (do 5,5 h) w `piec.yml`.

## Pilot SAT: 4 ustalone pięciokąty (szkielety 1–4) przy n = 42 i n = 43 — przebieg Actions 52351950622 (Claude, 29.12.2026)

| szkielet | n = 42 | n = 43 |
|---|---|---|
| 1 | przerwane (20 000 s) | przerwane (20 000 s) |
| 2 | przerwane (20 000 s) | przerwane (20 000 s) |
| 3 | przerwane (20 000 s) | przerwane (20 000 s) |
| 4 | przerwane (20 000 s) | przerwane (20 000 s) |

CaDiCaL nie rozstrzygnął żadnego przypadku, nawet przy n = 42, gdzie rozwiązania istnieją (szkielety pochodzą z grafów
katalogu). Ustalenie czterech rozłącznych pięciokątów nie upraszcza problemu wystarczająco: wynik negatywny, ta droga
wymaga silniejszych redukcji (np. ustalenia całego sąsiedztwa szkieletu) albo innego podejścia.
