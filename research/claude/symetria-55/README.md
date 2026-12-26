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

## Inwolucje (rząd 2) dla n = 43 — uruchomione 24.12.2026

Inwolucja na 43 wierzchołkach ma k par i 43 − 2k punktów na osi (k = 1…21). Bez łamania symetrii nawet kalibracja (42 wierzchołki, 21 par, rozwiązania znane: 116 grafów) nie kończy się w 10 minut.

**Łamanie symetrii (`--sb`, tylko p = 2):** zamiana bliźniaków w parze a ≠ 0 zamienia kolory krawędzi (0, 2a) i (0, 2a+1), więc wolno żądać B_a ≥ C_a; przestawienie par 1…k−1 pozwala posortować je po typie B_a + C_a. `kontrola_sb.py`: zbiór klas izomorfizmu rozwiązań z łamaniem i bez jest ten sam dla (3,4,8) z 3 i 4 parami oraz (3,5,13) z 6 parami; dla (4,4,16/17) pełna lista bez łamania nie mieści się w 4 minutach.

**Redukcja dla k = 21:** przy 21 parach na osi leży 1 wierzchołek v, a G − v to graf (5,5,42) z inwolucją bez punktów stałych. Żaden z 328 znanych grafów (5,5,42) nie ma przedłużenia o wierzchołek (`../krzywa-przezycia/rozszerzenia.c`, 0 dla wszystkich). Jeśli 116 znanych grafów z taką inwolucją to wszystkie, przypadek k = 21 jest UNSAT.

**Przebiegi:** PC (6 procesów CaDiCaL 1.5.3, start 10:25, `uruchom_rz2.ps1`, `gen_sym_cnf.py` daje CNF identyczny z `sym55.py`; SHA-256: n=42 k=21 87d5d9b8…, n=43 k=21 7449c95f…): 42/k=21 (kalibracja, oczekiwane SAT), 43/k=21, 20, 19, 18, 17. Chmura: 42/k=21 i 43/k=21 niezależnie (pysat). Wyniki: `wyniki_rz2/` na PC, potem tutaj.

**Stan 24.12, 12:28:** wszystkie 6 procesów na PC działa (po ok. 92 min procesora każdy, 200–280 MB), żaden nie skończył, także kalibracja 42/k=21, w której rozwiązanie na pewno istnieje. Przebiegi w chmurze zostały przerwane przy wyłączeniu środowiska, bez wyniku.

### Stan 24.12.2026, 18:30 (kontrola zaplanowana)
Wszystkie 6 procesów CaDiCaL na PC żyje (heartbeat `ZYCIE.txt` co 5 min, ostatni wpis 18:27).
Każdy zużył ok. 6 h CPU (21 500–21 700 s), pamięć 220–340 MB. Pliki wynikowe są nadal puste: nie ma ani SAT, ani UNSAT.
Kalibracja 42/k=21 też jeszcze nie dała SAT, choć 116 znanych grafów ma taką inwolucję.
To oznacza, że kodowanie z inwolucją jest dla solvera trudne. Brak wyniku dla 43 nie jest więc żadną wskazówką.

### Stan 24.12.2026, 23:15: kierunek WSTRZYMANY
Procesy na PC zakończyły się między 20:47 a 20:52 (ostatni wpis w ZYCIE.txt), po ok. 10,5 h. Nie ma żadnego wyniku.
Kalibracja 42/k=21 (znana odpowiedź SAT) nie zakończyła się w tym czasie, więc obecne kodowanie inwolucji jest za słabe dla 43 wierzchołków.
Decyzja M. Machury: na razie nie kontynuujemy. Wciąż obowiązują wyniki z DRAT: brak automorfizmów rzędu ≥17 i rzędu 11.

## Symetrie grafów (5,5) na 42 wierzchołkach: test kompletności katalogu (25.12.2026)
Cel: pokazać, że każdy graf (5,5,42) z automorfizmem rzędu pierwszego p ≥ 3 jest w katalogu.
W katalogu nie ma takich grafów (|Aut| ∈ {1, 2}), więc chodzi o wynik UNSAT dla każdego typu (p, k).
Wniosek byłby taki: brakujący graf (5,5,42), jeśli istnieje, ma |Aut| = 2^a.
Skrypty: `uruchom42.sh` (chmura: CaDiCaL 3.1.1 z DRAT i drat-trim) i `uruchom42_pc.ps1` (PC: CaDiCaL 1.5.3, 4 wątki, 30 min na typ, bez DRAT).
Wyniki: `wyniki42.jsonl` (chmura) i `wyniki42_pc/wyniki.jsonl` (PC).

| p | k | punkty stałe | wynik |
|---|---|---|---|
| 41, 37, 31, 29, 23 | 1 | 1, 5, 11, 13, 19 | UNSAT, DRAT |
| 19 | 1, 2 | 23, 4 | UNSAT, DRAT |
| 17 | 1, 2 | 25, 8 | UNSAT, DRAT |
| 13 | 2, 3 | 16, 3 | UNSAT, DRAT |
| 11 | 2, 3 | 20, 9 | UNSAT, DRAT |
| 7 | 2, 3, 4 | 28, 21, 14 | UNSAT, DRAT (63–87 s) |
| 13 / 11 / 7 | 1 / 1 / 1, 5, 6 | | chmura: brak wyniku po 200 s; liczone na PC |
| 5 (k = 1–8), 3 (k = 1–14), 2 (k = 1–20, z punktami stałymi) | | | liczone na PC od 25.12 20:34 |

Uwaga: typ p = 2, k = 21 (inwolucja bez punktów stałych) istnieje, bo ma go 116 grafów z katalogu, więc nie jest liczony.
Wyklucza się tylko inwolucje z punktami stałymi, których w katalogu nie ma.

### Wynik z PC (25.12 20:34 – 26.12 02:39, 4 wątki, CaDiCaL 1.5.3, 30 min na typ, bez DRAT; `wyniki42_pc.jsonl`)
| p | k | wynik |
|---|---|---|
| 13 | 1 | **UNSAT** w 668 s (bez DRAT) |
| 11 | 1 | brak wyniku po 30 min |
| 7 | 1, 5, 6 | brak wyniku po 30 min |
| 5 | 1–8 | brak wyniku po 30 min |
| 3 | 1–14 | brak wyniku po 30 min |
| 2 | 1–20 (z punktami stałymi) | brak wyniku po 30 min |
Razem: 1 UNSAT i 46 bez wyniku. Nie było żadnego SAT, czyli żadnego nowego grafu.
Siedem wpisów ma pusty wynik, bo limit czasu przerwał zapis wiersza statusu. W ich plikach .txt jest to samo: brak wyniku.
**Stan twierdzenia dla n = 42:** wykluczone (DRAT) są wszystkie typy rzędów p ≥ 17, rzędy 13 i 11 z k = 2, 3 oraz rząd 7 z k = 2, 3, 4.
Bez DRAT wykluczony jest typ 13:1. Otwarte: 11:1, 7:1/5/6, wszystkie typy rzędów 5 i 3 oraz inwolucje z punktami stałymi.
Dalej: GitHub Actions (zgoda M. Machury), zadania do 6 h, potem podział na podprzypadki.

### GitHub Actions, przebieg 51892410909 (start 26.12 03:47 UTC): stan częściowy o 09:30 UTC
Błąd w pliku zadań: `bash -e` przerywał krok, gdy CaDiCaL zwracał 20 (UNSAT) albo timeout zwracał 124. Wiersz z wynikiem nie powstawał.
Wyniki odczytano z kodów wyjścia w logach zadań (20 = UNSAT, 10 = SAT, 124 = limit). Poprawka (set +e, if: always()) jest wysłana z [skip ci], więc obecny przebieg liczy dalej bez dublowania.
| typ | wynik (GitHub, CaDiCaL rel-2.1.3, bez DRAT) |
|---|---|
| 11:1 | **UNSAT** po ok. 8 min |
| 7:5 | **UNSAT** po ok. 18 min |
| 2:21 (kalibracja, oczekiwane SAT) | brak wyniku po 5 h 40 min (jak wcześniej na PC: kalibracja nadal niepotwierdzona) |
| 3:1–3:7, 5:1–5:8, 7:1, 7:6 | brak wyniku po 5 h 40 min |
| pozostałe 27 typów | w toku albo w kolejce |

### Dowód, że kalibracja 2:21 ma rozwiązanie (26.12.2026, `kalibracja_2_21.py`)
Każdy z 116 grafów katalogu z inwolucją bez punktów stałych (inwolucję znajduje pynauty) przenumerowano tak, żeby pary miały numery (2c, 2c+1).
Graf dopełniono, gdy krawędź 0–1 była niebieska, bo klauzula [1] wymaga czerwonej.
Wynikające wartości zmiennych orbit spełniają wszystkie 850 669 klauzul CNF z `gen_sym_cnf.py 5 5 42 2 21`, i to dla wszystkich 116 grafów.
CNF jest więc spełnialny i ma co najmniej 116 różnych świadków.
Brak wyniku po 5 h 40 min oznacza, że solver nie trafił w rozwiązanie, a nie że go nie ma.

### Inny rodzaj solvera na kalibracji 2:21 (26.12.2026)
`probsat.c`: lokalne przeszukiwanie probSAT (Balint–Schöning), czyli solver do znajdowania rozwiązań, a nie do dowodzenia UNSAT.
Dwa przebiegi po 240 s skończyły się 147 i 157 niespełnionymi klauzulami (najlepszy stan), daleko od 0, choć 116 rozwiązań istnieje.
Wniosek: sama zmiana solvera na lokalne przeszukiwanie nie pomaga. CDCL (CaDiCaL) też nie znalazł rozwiązania w 5 h 40 min.
Potrzebna jest struktura problemu: podział na podprzypadki, mocniejsze łamanie symetrii, ruchy dopasowane do grafów (jak w przeszukiwaniach Exoo) albo start od grafów z katalogu.

### GitHub Actions 51892410909: druga tura (stan 26.12 15:30 UTC, z kodów wyjścia w logach)
42 z 47 zadań zakończone. UNSAT: tylko 11:1 i 7:5 (już opisane wyżej).
Limit 5 h 40 min (kod 124) przekroczyły wszystkie pozostałe zakończone typy: 7:1, 7:6, 5:1–5:8, 3:1–3:14, 2:1–2:15 i kalibracja 2:21.
Nie było żadnego SAT (kod 10), więc nie utracono żadnego modelu. W toku: 2:16–2:20.
Wniosek: przy obecnym kodowaniu i 6 h na zadanie typy rzędów 5, 3 i 2 są poza zasięgiem, tak jak kalibracja, która na pewno jest SAT.
Dalej potrzebny jest podział na podprzypadki albo silniejsze łamanie symetrii, a nie dłuższe liczenie.
