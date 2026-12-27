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
