# Zbiory warunków dla rodzin brzegowych (30.12.2026, Claude, na prośbę M. Machury)

`zbiory.html` — diagram Venna (sam lód / ładunek ≥ 2 / R nieznane), macierz przynależności 10 rodzin do 13 zbiorów
(twierdzenie lub pomiar) i podobieństwo do (5,5,42). Dane w tablicach `F` i `C` w skrypcie strony; liczby pochodzą z
`research/claude/luz/wyniki/` (wybielanie, kostki, kalibracja_faz, pokrycie). Najważniejsza część wspólna: sam lód ∩ ładunek ≥ 2
= {(5,5,42), (4,6,35)} — obie rodziny o nieznanym R i katalogach znalezionych wyszukiwaniem.

## Nauka ładunku c na rodzinach pewnych (30.12.2026, `deficyt.py`, `sasiedztwa_fazy.py`, wyniki `wyniki_c.txt`)

**Tożsamość (dowód w jednej linii):** dla wierzchołka o czerwonym stopniu d w grafie (s,t,n) deficyty a = R(s−1,t)−1−d ≥ 0 i
b = R(s,t−1)−1−(n−1−d) ≥ 0 sumują się do R(s−1,t)+R(s,t−1)−1−n; przy n = R−1 to dokładnie c. Ładunek = łączny deficyt sklejania
przy każdym wierzchołku. R = R(s−1,t)+R(s,t−1)−δ_min, gdzie δ_min to najmniejszy osiągalny łączny deficyt.

**Widmo (a,b) na brzegu (pomiar):** (3,t): głównie (0,c) — czerwone sąsiedztwo ekstremalne, cały deficyt po stronie niebieskiej;
(4,5,24): skupione w środku, (3,4) 55%, (2,5) 33%, skrajne (0,7),(7,0) ≈ 0,01%; (5,5,42): tylko (2,5)…(5,2).

**Hipoteza „sąsiedztwa omijają kryształy/lód rodziny wewnętrznej” — FAŁSZ:** w (4,5,24) niebieskie sąsiedztwa to grafy (4,4,m),
a lód jest w nich nadreprezentowany 10–38 razy względem katalogu (m = 12…15); kryształ (4,4,17) jest sąsiedztwem 1979 razy.
**Co jest prawdziwym ograniczeniem:** sąsiedztwami bywa tylko mała część klas wewnętrznych (m = 12: 43 004 z 1 449 166, m = 13:
89 368 z 1 184 231, m = 15: 172 z 640). Następny krok: nauczyć się, które klasy wewnętrzne mogą być sąsiedztwem (na pewnych
rodzinach), i przenieść regułę na (5,5), gdzie rodzina wewnętrzna (4,5) jest pełna i pewna — bez zależności od katalogu 656.

## Weryfikacja i krok 1 nauki (30.12.2026, `weryfikacja.py`, `uczenie.py`, wyniki `wyniki_uczenie.txt`)

**Niezależna weryfikacja rdzenia** (inny algorytm: największy zbiór samopodtrzymujący przez usuwanie od góry, wprost z definicji
z `Rdzen.lean`; inny język i kod niż `wybielanie.c`): (4,4,12), (4,4,13), (4,4,14) po 20 000 grafów, (4,4,15), (4,4,16), (4,4,17),
(3,6,16), (3,7,22) w całości, (4,5,24) 3000 grafów, (5,5,42) 3 grafy — **0 różnic**.
**Fazy sąsiedztw bez katalogu** (rdzeń liczony wprost dla każdego sąsiedztwa, bez dopasowania do katalogu): (4,5,24) m = 15: 41,34% lód
(tak samo jak z katalogu), m = 16 i 17: 100% (zgodnie z tym, że jedyne grafy (4,4,16), (4,4,17) są lodem). Liczby wystąpień czerwonych
sąsiedztw (m = d) i niebieskich (m = 23 − d) zgadzają się parami (np. 2 800 499), tak jak muszą. Wynik o nadreprezentacji lodu wśród
niebieskich sąsiedztw (4,5,24) jest więc potwierdzony dwiema metodami (to pomiar, nie twierdzenie).

**Krok 1 — która cecha odróżnia klasy wewnętrzne będące sąsiedztwem (AUC):** we wszystkich trzech rodzinach najsilniejsza i o tym samym
kierunku jest liczba krawędzi: czerwone sąsiedztwa (4,5,24) to grafy (3,5,m) o większej liczbie krawędzi (AUC 0,91–1,00), a niebieskie
sąsiedztwa — grafy o mniejszej liczbie czerwonych krawędzi, czyli gęstsze w kolorze niebieskim ((4,4,m): 0,11–0,29; (3,6,m) w (3,7,22):
0,07–0,12; (3,5,m) w (3,6,17): 0,09–0,16). Sąsiedztwa są blisko maksimum krawędzi swojego koloru. To ta sama dźwignia co ograniczenia
liczby krawędzi e(s,t,n) McKaya–Radziszowskiego (1997) i nasz `Zapas43` — potwierdzenie, nie nowość. Luz, symetria i faza dają słabsze,
niespójne sygnały (AUC 0,3–0,8).

## Punkt 4: hipergraf konfliktów H klastrów (5,5,42) (30.12.2026, `hipergraf.py`, wyniki `wyniki_hipergraf.txt`)

Twierdzenie A2 (`Rdzen.dobre_przelacz_iff`) sprawdzone na wszystkich 208 klasach spełniających warunek zarodka: |Ind(H)| równa się
liczbie dobrych podzbiorów policzonej wprost w 208 z 208. Wszystkie krawędzie konfliktu mają rozmiar 2: H jest zwykłym grafem.

| składowa | wolnych k | H | |Ind(H)| (kolorowania z etykietami) | klas | zarodków w składowej |
|---|---|---|---|---|---|
| 128 | 7 | pusty | 2^7 = 128 | 128 | 128 |
| 48 | 6 | pusty | 2^6 = 64 | 48 | 48 |
| 4 | 2 | pusty | 2^2 = 4 | 4 | 4 |
| 12 | 4 | jedna krawędź K2 | 3 · 2^2 = 12 | 12 | 4 |
| 40 | 6 | ścieżka P3 (dwie krawędzie ze wspólnym końcem) | 5 · 2^3 = 40 | 40 | 8 |
| 96 | 8 | cykl C4 | 7 · 2^4 = 112 | 96 | 16 |

Stąd dokładny schemat: 656 = 2 · (128 + 48 + 4 + 12 + 40 + 96), gdzie klastry to Ind(H) dla H ∈ {pusty, K2, P3, C4} razy wolne
krawędzie bez konfliktu; 64 → 48 i 112 → 96 to sklejenie wierzchołków kostki przez automorfizmy (Burnside), w pozostałych żadnego sklejenia.
Konflikt = para wolnych krawędzi w jednej piątce, której pozostałe 8 krawędzi jest zamrożonych w kolorze zakazanym; konfliktów
trzech i więcej krawędzi nie ma (pomiar). W pełnych kostkach każda klasa jest zarodkiem, w pozostałych tylko część (4/12, 8/40, 16/96).

## Punkt 5: hipergraf konfliktów w rodzinach o znanym R (30.12.2026, `wyniki_hipergraf_rodziny.txt`)

Klastry zamrożone (lód) z pełnych katalogów; (3,8,27) i (4,5,24): pierwsze 4000 klas lodu z wolnymi ≤ 14.

| rodzina | lód zbadany | zarodki | A2: |Ind(H)| = wprost | rozmiary konfliktów w zarodkach | niezarodki: typy więzów |
|---|---|---|---|---|---|
| (4,4,12) | 8 | 8 | 8/8 | brak (pełne kostki, 6 wolnych) | — |
| (4,4,13) | 21 | 21 | 21/21 | brak (pełne kostki) | — |
| (4,4,14) | 40 | 0 | — | — | (1,1), (2,0) |
| (4,4,15) | 58 | 14 | 14/14 | brak | (1,1), (2,0) |
| (3,7,22) | 12 | 6 | 6/6 | brak | (1,1), (2,0) |
| (3,8,27) | 4000 | 1297 | 1297/1297 | 2 (543 razy) | (1,1) najczęściej, też (1,2), (2,1), (3,0)… |
| (4,5,24) | 4000 | 526 | 526/526 | 2 (229), 3 (1), 4 (2) | jak wyżej |
| (5,5,42) | 328 | 208 | 208/208 | 2 (84) | — (każda składowa ma zarodek) |

Typ (p, q): groźny więz, w którym p wolnych krawędzi trzeba zmienić, a q wolnych krawędzi już ma kolor zakazany (musi zostać).
**Algebra ogólna:** klaster = zbiór rozwiązań układu klauzul „nie (zmień wszystkie z P i żadnej z N)”; zarodek ⇔ wszystkie N puste
(kompleks niezależności, A2); typ (1,1) to implikacja „zmiana a wymusza zmianę b”, więc klastry bez zarodka to rozwiązania układów
z implikacjami (2-SAT). **Pomiar:** A2 potwierdzone bez wyjątku (2 092 zarodki); konflikty prawie zawsze dwuelementowe, ale nie zawsze
((4,5,24): jeden 3- i dwa 4-elementowe), więc „tylko pary” nie jest prawem. Daleko od brzegu ((4,4,12), (4,4,13)) każdy lód to pełna
kostka; na brzegu pełnych rodzin są klastry bez zarodka ((3,7,22): składowa 6 klas, (4,4,14): wszystkie 40 klas).

## Czy każda zamrożona składowa ma zarodek? (30.12.2026, `skladowe_zarodki.py`, wyniki `wyniki_skladowe_zarodki.txt`)

Składowe = przejścia przez miękkie krawędzie między klasami lodu. We wszystkich rodzinach **0 przejść z lodu poza lód** — zgodnie
z twierdzeniem `Rdzen.zamrozona_flip` (rdzeń stały w składowej), kolejne niezależne sprawdzenie.

| rodzina | składowe lodu | z zarodkiem (monotoniczne, Ind(H)) | bez zarodka (z implikacjami) |
|---|---|---|---|
| (4,4,14) | 1 | 0 | 1 (40 klas) |
| (4,4,15) | 4 | 2 (14 klas) | 2 (44 klasy) |
| (3,7,22) | 6 | 5 (6 klas) | 1 (6 klas) |
| (3,8,27) | 2421 | 1919 (11 453 klasy) | 502 (9242 klasy) |
| (4,5,24) | 1198 | 768 (6582 klasy) | 430 (19 193 klasy) |
| (4,6,35) częściowy | 2 | 0 | 2 (37 klas) |
| (5,5,42) znany | 6 | **6 (328 klas)** | 0 |

W pełnych rodzinach brzegowych są oba rodzaje klastrów, a te bez zarodka są większe ((4,5,24): średnio 44,6 klasy wobec 8,6).
Znany (5,5,42) ma wyłącznie klastry monotoniczne; częściowy katalog (4,6,35), też z wyszukiwania, ma wyłącznie bez zarodka — więc
monotoniczność nie jest prostym skutkiem metody szukania. Co to znaczy, nie wiadomo (pomiar, nie wniosek).

## Sąsiedztwa znanego (5,5,42) jako grafy (4,5,d) (30.12.2026, `sasiedztwa55.py`, wyniki `wyniki_sasiedztwa55.txt`)

Wszystkie 27 552 sąsiedztwa (czerwone i niebieskie, d = 19…22) to 908 klas grafów (4,5,d) i **wszystkie 908 są wodą** (rdzeń trywialny).
(5,5,42) jest w całości lodem, a każdy jego kawałek lokalny jest płynny: zamrożenie powstaje dopiero przy sklejaniu dwóch sąsiedztw,
nie w żadnym z nich. Zgadza się to z obrazem pełnych rodzin: (4,5,d) przy d = 19…22 leży 2–5 poniżej brzegu (4,5,24), a poniżej brzegu
pełne katalogi są w 100% wodą ((4,4,m) dla m ≤ 11). Kontrola: liczby czerwonych sąsiedztw o d wierzchołkach i niebieskich o 41 − d zgadzają
się parami (2255, 6075, 3921, 1525).

## Które wierzchołki trzymają lód (30.12.2026, `klucz.py`, wyniki `wyniki_klucz.txt`)

Wierzchołek v grafu-lodu G jest krytyczny, gdy G − v jest wodą (jego usunięcie topi cały rdzeń).

| rodzina | n | grafów lodu | wierzchołków krytycznych |
|---|---|---|---|
| (4,4,13) | 13 | 21 | 12–13 |
| (4,4,14) | 14 | 40 | 12 |
| (4,4,15) | 15 | 58 | 12 lub 15 |
| (3,7,22) | 22 | 12 | 20–22 |
| (4,5,24) | 24 | 25 775 | 24 w 24 049 grafach (93%), 18–23 w pozostałych |
| (3,8,27) | 27 | 20 695 | 27 w 20 654 grafach, 26 w 41 |
| (4,6,35) częściowy | 35 | 37 | 28 |
| **(5,5,42) znany** | 42 | 328 | **6 w 312 grafach, 4 w 12, 2 w 4** |

**Pomiar:** we wszystkich rodzinach poza (5,5,42) lód jest kruchy — usunięcie prawie każdego wierzchołka topi cały rdzeń.
W (5,5,42) lód jest odporny: topi go usunięcie tylko 2–6 z 42 wierzchołków. To nie jest efekt rozmiaru ani metody szukania:
(4,6,35) ma 35 wierzchołków, pochodzi z wyszukiwań i jest kruchy (28 z 35). Wierzchołki krytyczne (5,5,42) prawie nigdy nie są
końcami krawędzi wolnych. Co to znaczy — otwarte; zgadza się z wynikiem Lieby'ego–McKaya, że inne grafy (5,5,42) nie mają z katalogiem
wspólnego podgrafu na 37 wierzchołkach (duże podgrafy (5,5,42) wciąż są lodem).

## Krotność podtrzymań i szukanie cechy P (31.12.2026, `krotnosc.py`, `cechy.py`, wyniki `wyniki_krotnosc_cechy.txt`)

**Krotność** = ile zbiorów zakazanych wymusza daną krawędź zamrożoną wewnątrz rdzenia. Średnio na krawędź: (4,4,15) 1,8; (3,7,22) 2,9;
(4,5,24) 3,4; (3,8,27) 3,8; (4,6,35) 7,4; **(5,5,42) 13,4**. W każdej rodzinie są krawędzie o krotności 1 (minimum 1 wszędzie, jak
wymaga definicja rdzenia). Wysoka krotność tłumaczy część odporności lodu (5,5,42), ale nie całą: (4,6,35) ma krotność 7,4 i jest kruchy.

**Cecha P (pomiar, kandydaci):** jedyna nietrywialna cecha, którą ma każdy graf brzegowy w kilku rodzinach, to „jest wierzchołek z a = 0”
(czerwone sąsiedztwo maksymalne) — ale tylko w rodzinach (3,t): (3,4,8), (3,6,17), (3,7,22), (3,8,27) i kryształach; w (4,5,24) ma ją 0,27%
grafów, w (5,5,42) żaden. Dla (3,t) to znaczy: każdy graf (3,t,R−1) ma wierzchołek czerwonego stopnia t − 1. Nie wiem, czy to jest znane
twierdzenie — do sprawdzenia w literaturze; do (5,5) się nie przenosi. Cechy wspólnej dla rodzin z (4,5) i (5,5) nie znaleźliśmy.

## Pilot BrakStopnia42 24 (31.12.2026, `sklejanie24.py`, wyniki `wyniki_sklejanie24.txt`)

Kodowanie: czerwone sąsiedztwo v = ustalony graf (4,5,24), 17 niebieskich sąsiadów, 544 zmienne, ~382 tys. klauzul (brak K5).
Kontrola: sąsiedztwo stopnia 22 znanego (5,5,42) → SAT (generator poprawny). 14 grafów (4,5,24) z całego katalogu: żaden nie
rozstrzygnięty w 90 min (CaDiCaL 2.1.3). Samo przeszukiwanie jest więc za drogie dla 352 366 grafów. Wersja 2: łamanie symetrii
(17 wierzchołków B wymiennych → wiersze krawędzi do G leksykograficznie niemalejące; poprawne dla UNSAT).

### Pilot v2 sklejania stopnia 24 (łamanie symetrii, przebieg 52955777417)
Wszystkie 9 zadań, łącznie z kontrolą, przekroczyło limit 5400 s (kod 124). W v1 kontrola dawała SAT w ok. 13 min, więc łamanie symetrii w tej postaci spowolniło solver i nic nie rozstrzygnęło. Szczegóły: `wyniki_sklejanie24.txt`.

### Pilot v3 (klauzule świadków, przebieg 52971460014)
Kontrola: SAT w 146 s (v1: ok. 13 min). Wszystkie 8 instancji stopnia 24: limit 5400 s. Świadkowie przyspieszają SAT około 5 razy, ale nie dają UNSAT w 90 minut. Pilot v4 (czerwona K4 w B, workflow `sklejanie_k4`) w toku.
