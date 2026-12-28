# Reszty wzoru dodawania i postać „całkowa” (27.12.2026)
Reszta: c(s,t) = R(s−1,t) + R(s,t−1) − R(s,t). Znane dokładnie: (3,3) 0, (3,4) 1, (3,5) 0, (3,6) 2, (3,7) 2, (3,8) 3, (3,9) 1, (4,4) 0, (4,5) 7.
Ograniczenia: (3,10) ∈ {5,6} (bo 40 ≤ R ≤ 41), (4,6) ∈ 3…7, (5,5) ∈ 4…7.

## Tożsamość „całkowa” (dokładna, sprawdzona)
R(s,t) = C(s+t−2, s−1) − Σ_{i,j ≥ 3} c(i,j) · C((s−i)+(t−j), s−i)
Każda reszta to „źródło”, które rozchodzi się do wyższych liczb z wagą równą liczbie ścieżek. To dyskretny odpowiednik całki z funkcją Greena.
R(5,5) = 70 − 6 [reszty (3,4),(4,3)] − 14 [reszty (4,5),(5,4)] − c(5,5) = 50 − c(5,5).

## Przeszukanie wzorów na resztę (`reszty.py`, `reszty3.py`)
Cechy: s, t, s+t, st, s², t², R(s−1,t), R(s,t−1), parzystość, reszty mod 3 i 4, C(s+t−2,s−1).
- Wzory (a·f1 + b·f2 + c)//k, a,b ∈ −3…3, k ∈ {1,2,3,4,6}, c ∈ −12…12: **0** zgodnych z 9 resztami. Także 0 w każdym teście „bez jednego punktu”.
- Wzory (a·f1 + b·f2 + d·f3 + c)//k, współczynniki −2…2, k ≤ 4, c ∈ −30…30 (ok. 11 mln wzorów): **0** zgodnych.
Wniosek: reszty nie są prostą funkcją (s,t) ani sąsiednich R. Hipoteza „reszta = 7 dla wszystkich dużych przypadków” odpada, bo wymagałaby R(3,10) = 39, a udowodniono R(3,10) ≥ 40. Wersji „7 tylko dla s ≥ 4” to nie obala, ale ma ona za sobą jeden dokładny punkt, (4,5).

## Mapa ładunków z oficjalnej tabeli (Radziszowski DS1.18, 2026, tabele Ia i Ib; `mapa.py`)
Przedziały c(s,t) liczone z dolnych i górnych granic sąsiadów:
- dokładne: (3,3…9) = 0, 1, 0, 2, 2, 3, 1; (4,4) = 0; (4,5) = 7
- wąskie: (3,10) 5–6, (4,6) 3–7, (5,5) 4–7, (3,11) 1–5
- dalej szerokie: np. (5,6) 0–27, (6,6) 0–68
Dwie hipotezy:
| wiersz | „znane konstrukcje optymalne” (R = dolna granica) | „górne granice prawdziwe” |
|---|---|---|
| s = 4, t = 4…10 | 0, 7, 7, 10, 18, 22, 21 | 0, 7, 3, 5, 7, 10, 11 |
| s = 5, t = 5…10 | 7, 20, 28, 38, 41, 76 | 4, 1, 10, 19, 16, 36 |
| s = 6, t = 6…10 | 16, 67, 82, 84, 128 | 10, 23, 40, 54, 88 |
Przy pierwszej hipotezie ładunki rosną wzdłuż wierszy prawie równo. Przy drugiej skaczą, np. (5,6) = 1 obok (5,5) = 4 i (4,6) = 3.
To słaba poszlaka za dolnymi granicami. Dokładne dane też mają skoki: (3,9) = 1 obok (3,8) = 3. Jest to więc wskazówka, nie dowód.

## Rozbicie na dwa człony (28.12.2026)
R(s,t) = **pierwszy człon** C(s+t−2, s−1) − **drugi człon**, gdzie drugi człon = część odziedziczona (znane ładunki poniżej × liczba ścieżek, liczona dokładnie) + własny ładunek c(s,t).
| (s,t) | pierwszy | odziedziczony | własny ładunek | R | ładunek względny c / (suma sąsiadów) |
|---|---|---|---|---|---|
| (3,4) | 10 | 0 | 1 | 9 | 0,100 |
| (3,5) | 15 | 1 | 0 | 14 | 0 |
| (3,6) | 21 | 1 | 2 | 18 | 0,100 |
| (3,7) | 28 | 3 | 2 | 23 | 0,080 |
| (3,8) | 36 | 5 | 3 | 28 | 0,097 |
| (3,9) | 45 | 8 | 1 | 36 | 0,027 |
| (3,10) | 55 | 9 | 5–6 | 40–41 | 0,109–0,130 |
| (4,4) | 20 | 2 | 0 | 18 | 0 |
| (4,5) | 35 | 3 | 7 | 25 | 0,219 |
| (4,6) | 56 | 13 | 3–7 | 36–40 | 0,070–0,163 |
| (5,5) | 70 | 20 | 4–7 | 43–46 | 0,080–0,140 |
W wierszu s = 3 część odziedziczona to suma wcześniejszych ładunków w wierszu (0, 0, 1, 1, 3, 5, 8, 9).
Dla (5,5) drugi człon wynosi 24–27, z czego 20 jest znane dokładnie. Niewiadoma to tylko własny ładunek 4–7.
**Test hipotezy „stały ładunek względny”** (średnio 0,089): błąd „ukryj jedną” 1,41 ładunku. Dla (4,5) przewiduje 2,8 zamiast 7.
Daje R(3,10) ≈ 41,9, a udowodniono R(3,10) ≤ 41, więc hipoteza jest **obalona**. Przewidywania dla (5,5) ≈ 45,6 i (4,6) ≈ 39,2 są zatem niewiarygodne.

## Przeniesienie ciągu ładunków z wiersza 3 do wiersza 4 (28.12.2026)
Reguły c4(t) = a·c3(t+δ1) + b·c3(t+δ2) + e, gdzie a, b ∈ −3…7, e ∈ −3…7, przesunięcia −2…1.
Muszą spełniać c(4,4) = 0, c(4,5) = 7 oraz przedziały z oficjalnych granic: c(4,6) ∈ 3…7, c(4,7) ∈ 1…14, c(4,8) ∈ 0…27.
Przeżywa 7 różnych reguł, np. 3…6·c3(t−2) + 7·c3(t−1), 1·c3(t−1) + 3·c3(t+1), 3·c3(t−1) + 2·c3(t+1) oraz −c3(t) + 3·c3(t+1) + 1.
Przewidywania dla (4,6): ładunek 3, 4, 5 lub 6, czyli R(4,6) = 40, 39, 38 albo 37. Reguły się nie zgadzają, bo dopasowują w praktyce tylko 2 dokładne punkty.
**Ta sama reguła przeniesiona wyżej (wiersz 4 → 5)** daje dla (5,5) ładunek 0 we wszystkich 8 przypadkach, w których da się ją policzyć. To oznacza R(5,5) = 50, a udowodniono ≤ 46.
**Hipoteza „ten sam mechanizm przejścia między wierszami” jest obalona.** Ładunki kolejnych wierszy nie powstają z poprzednich jedną prostą regułą.
