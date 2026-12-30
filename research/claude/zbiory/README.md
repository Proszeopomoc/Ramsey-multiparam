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
