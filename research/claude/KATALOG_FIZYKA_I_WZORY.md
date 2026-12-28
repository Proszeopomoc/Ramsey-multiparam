# Katalog: wzory i zjawiska „fizyczne” w liczbach Ramseya, ze statusem (28.12.2026)
Legenda statusu: **T** = twierdzenie (dowód znany, sprawdzone na grafach), **L** = jest już w Lean (`lean/RamseyCore`), **P** = pomiar na grafach (nie twierdzenie), **H** = hipoteza.

## A. Twierdzenia, czyli kandydaci do Lean
| # | wzór / fakt | odpowiednik fizyczny | status | sprawdzenie na grafach |
|---|---|---|---|---|
| A1 | R(s,t) ≤ R(s−1,t) + R(s,t−1) | addytywność | T, L (`Recursion.lean`) | wszystkie znane wartości |
| A2 | tożsamość „całkowa”: R = C(s+t−2,s−1) − Σ c(i,j)·C((s−i)+(t−j), s−i), gdzie c to ładunek | pole od ładunków (funkcja Greena) | T (algebra) | zgadza się co do jednego dla wszystkich znanych R (`reszty.py`) |
| A3 | c(s,t) ≥ 0 | ładunki jednego znaku | T (z A1) | wszystkie |
| A4 | c(s,t) = 0 ⇔ istnieje idealne sklejenie: graf na R(s−1,t)+R(s,t−1)−1 wierzchołkach, w którym każde sąsiedztwo jest ekstremalne | kryształ bez granic ziaren | T | C13(1,5) dla (3,5) i Paley 17 dla (4,4): sprawdzone dla każdego wierzchołka |
| A5 | oba sąsiednie R parzyste ⇒ c ≥ 1 (Greenwood–Gleason) | frustracja na nieparzystej sieci | T, L (`Parity.lean`, `ramsey_step_parity`) | (3,4): c = 1 |
| A6 | Goodman: minimalna liczba jednokolorowych trójkątów w K_n | energia frustracji stanu podstawowego | T, L (`Goodman.lean`) | dokładnie zgodne z pełnym przeliczeniem K6 (min 2) i K7 (min 4) |
| A7 | funkcja podziału Z_n(x) = Σ N_m x^m; N_0 = 0 ⇔ n ≥ R | zero Lee–Yanga w punkcie przejścia | T (z definicji) | R(3,3): najbliższe zero 3 → 1 → 0,049 → 0 przy n = 6 |
| A8 | krotność zera w x = 0 = minimalna liczba złych klik | „ciepło resztkowe” | T | n = 6: 2, n = 7: 4 (= Goodman) |

## B. Zjawiska zmierzone (P), nie twierdzenia
| # | zjawisko | wynik | gdzie |
|---|---|---|---|
| B1 | porządek widma na granicy (statystyka r) | we wszystkich 11 rodzinach poniżej poziomu losowego | `sygnal/PRAWO_WIDMA.md` |
| B2 | kruchość: usunięcie 1–3 wierzchołków niszczy porządek | (5,5): 0,457 → 0,494 → 0,518 | jw. |
| B3 | skok fazowy: prawie dobre kolorowania (100 złych K5) są chaotyczne | (5,5) n = 42 | jw. |
| B4 | ostrość zamarzania rośnie z R (szumna) | (3,7) 0,38 ± 0,13; (5,5) 0,92 ± 0,12 | `panel/` |
| B5 | włókna: porządek ≈ 0,24·N^(−0,145) (×1,5 przy zegarze) | test na (3,8): model liniowy z zegarem obalony | `panel/` |
| B6 | kryształy (zegar na granicy) i stopy (bez zegara) | (5,5) jest „stopem”, widmowo bardziej chaotycznym niż przewiduje model | `panel/` |
| B7 | struktura antypodalna w grafach (5,5,42), także bez symetrii | d = 21 czysta w 33–34% grafów, zgodność 0,88 | `reszty/HIPOTEZY_SKLEJANIA.md` |
| B8 | częściowy zegar: zarodek 12 czystych cięciw odbudowuje graf w 3 s | losowe zarodki: 1 / 16 085 przy 42, 0 / 15 929 przy 43 | `zarodki/` |

## C. Hipotezy (H)
H1–H3 (widmo grafów nieznanych), H4 (włókna a pełność katalogu, nierozstrzygnięta), H5 (koszt sklejania kryształów), H6 (brak antypodów przy 43).
Wzór ρ = 4(1−r)² (tempo wzrostu z średniego ładunku względnego) jest heurystyczny. Twierdzeniem są tylko granice: ρ ≤ 3,45 wymusza średni r ≥ 0,071, a ρ ≥ √2 wymusza r ≤ 0,405, przy założeniu regularnego uśredniania.

## D. Plan Lean (realny)
Stan na 28.12.2026: punkt 2 (wymuszona regularność i „ładunek 0 ⇒ idealne sklejenie”, kierunek konieczny) jest już udowodniony w Lean: `perfect_gluing` w `lean/RamseyCore/Sklejanie.lean` na gałęzi `claude/lean-pieciokaty`. Pełna mapa jest w `lean/BLUEPRINT_SKLEJANIE.md`.
1. A2 (tożsamość ładunków): czysta algebra na funkcjach ℕ×ℕ → ℤ, indukcja. Łatwe.
2. Pierwszy krok A4: jeśli kolorowanie K_n, n = a + b − 1, nie ma czerwonej K_s ani niebieskiej K_t, a Ramsey(s−1,t,a) i Ramsey(s,t−1,b), to **każdy** wierzchołek ma dokładnie a−1 czerwonych sąsiadów (regularność wymuszona). Na bazie `Parity.lean` i `Recursion.lean`. Średnie.
3. Wniosek: A5 jest już w Lean. A2 i A4 dałyby w Lean pełny opis „kiedy ładunek jest zerem”, czyli matematyczną część obrazu fizycznego.
