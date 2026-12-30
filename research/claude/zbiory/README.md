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
