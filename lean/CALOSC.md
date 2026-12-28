# Całość: od klocków do ładunku c(5,5)

Claude, 28.12.2026, na prośbę M. Machury. Wszystko, co jest tu nazwane „sprawdzonym”, sprawdza publicznie
workflow `.github/workflows/lean.yml` (gałąź `claude/lean-pieciokaty`): `lake build` oraz `lean/Sprawdz.lean`,
który wypisuje aksjomaty każdego twierdzenia i przerywa, jeśli gdziekolwiek jest `sorry`.
Obliczenia liczbowe odtwarza `.github/workflows/odtworz.yml` (gałąź `claude/krzywa-przezycia`).

Oznaczenia pochodzenia:

* **[klocek]**: wynik znany z literatury; my go tylko zapisaliśmy w Lean albo przeliczyliśmy.
* **[GPT]**: część repozytorium napisana przez GPT (pliki z dopiskiem „GPT Astra” w historii git).
* **[nasze]**: sformułowanie, dowód w Lean albo pomiar powstały w tym repozytorium (M. Machura z Claude).
  „Nasze” nie znaczy „na pewno nikt wcześniej”: przegląd literatury był krótki (sekcja 6).

---

## 1. Jedno zdanie

Ładunek liczby Ramseya to c(s,t) = R(s−1,t) + R(s,t−1) − R(s,t), czyli o ile rekurencja Erdősa–Szekeresa
przeszacowuje prawdę. Dla (5,5): **c(5,5) = 50 − R(5,5)**. W Lean udowodniliśmy, że:

* c(5,5) ∈ [0, 7] (warunkowo: R(4,5) ≤ 25), a z granicą Angeltveita–McKaya c(5,5) ∈ [4, 7];
* **c = 7 ⇔ R(5,5) ≤ 43 ⇔ BlocksFourPent** (każde kolorowanie 43 wierzchołków z czterema rozłącznymi
  pięciokątami ma jednokolorowe K5);
* **c = 4 ⇔ istnieje kolorowanie 45 wierzchołków bez jednokolorowego K5**.

Wzór ładunków nie wybiera więc c. Wybrać c to dokładnie rozstrzygnąć R(5,5).

## 2. Mapa twierdzeń (plik → co mówi → pochodzenie)

| Twierdzenie (Lean) | Treść | Plik | Pochodzenie |
|---|---|---|---|
| `ramsey_step` | R(s+1,t+1) ≤ R(s,t+1) + R(s+1,t) | Recursion | [klocek] Erdős–Szekeres 1935 |
| `ramsey_step_parity` | −1, gdy obie liczby parzyste | Parity | [klocek] Greenwood–Gleason 1955 |
| `R34_eq_9`, `R35_eq_14`, `R44_eq_18` | dokładne wartości | Exact | [klocek] Greenwood–Gleason 1955 |
| `R55_not_42` | kolorowanie 42 wierzchołków bez K5 | R55Lower | [klocek] Exoo 1989 |
| `R55_le_58`, `R55_le_57` | R(5,5) ≤ 57 od zera | Sieve, Sieve57 | [nasze] słabsze od znanych 46, ale w pełni w Lean |
| `forced_regular`, `perfect_gluing` | na a+b−1 wierzchołkach stopnie są wymuszone; sąsiedztwa to świadkowie | Sklejanie | [klocek] (fakt znany), zapis w Lean [nasze] |
| `charge_identity` | F = W − Q c (wagi Pascala minus ładunki po ścieżkach) | Ladunki | [nasze] sformułowanie; matematycznie elementarne |
| `R55_one_unknown` | F(4,4) = 70 − 6 − 14 − c(5,5) | Ladunki | [nasze] |
| `PentagonPacking`, `CoreCover43`, `Anchor43`, `Profile*`, `VerifiedBlocks43` | redukcje do pięciokątów, rdzeni i profili | różne | [GPT] |
| `four_pentagons`, `upper_iff_blocks_four` | R(5,5) ≤ 43 ⇔ BlocksFourPent (przy PentFree45_16) | PentagonFour | [nasze] na klockach [GPT] |
| `R45_le_32` | R(4,5) ≤ 32 bezwarunkowo | Calosc | [klocek] |
| `R55_le_50`, `R55_window` | z R(4,5) ≤ 25: 43 ≤ R(5,5) ≤ 50 | Calosc | [klocek] w nowym zapisie |
| `charge_range`, `charge_range_AM` | c(5,5) ∈ [0,7], z AM ∈ [4,7] | Calosc | [nasze] |
| `charge_seven_iff`, `charge_four_iff` | wartość ładunku ⇔ jedno zdanie o kolorowaniach | Calosc | [nasze] |
| `charge_seven_iff_pentagons` | c = 7 ⇔ BlocksFourPent | Calosc | [nasze] połączenie |
| `charge_form_gives_R55` | most: wzór ładunków z c = 50 − r daje F(4,4) = r | Calosc | [nasze] |

Aksjomaty wszystkich: tylko standardowe (`propext`, `Classical.choice`, `Quot.sound`), bez `sorry`.

## 3. Hipotezy (jawne argumenty, nie aksjomaty)

| Hipoteza | Znaczenie | Status | Źródło |
|---|---|---|---|
| `h45 : Ramsey 4 5 25` | R(4,5) ≤ 25 | udowodnione komputerowo; **sformalizowane w HOL4** | McKay–Radziszowski 1995; Gauthier–Brown 2024 |
| `h46 : Ramsey 5 5 46` | R(5,5) ≤ 46 | udowodnione komputerowo, bez formalizacji | Angeltveit–McKay 2024 |
| `hp : PentFree45_16` | każde (4,5)-kolorowanie 16 wierzchołków ma pięciokąt | SAT + certyfikat DRAT | [nasze], `research/claude/pieciokat-prog/` |

Przeniesienie `h45` do Lean to duży, osobny projekt: dowód HOL4 używa własnego solvera i sprawdzania
izomorfizmów, a autorzy piszą, że dowodu samym SAT-em nie znają.

## 4. Co daje połączenie

1. **Jedna niewiadoma.** Wszystkie mniejsze ładunki są znane: c(3,4) = 1, c(4,5) = 7, reszta 0. Cała
   niepewność R(5,5) siedzi w jednej liczbie c(5,5), a rekurencja daje R(5,5) = 70 − 6 − 14 − c.
2. **Każda wartość c ma swój test.** Zamiast „znaleźć wzór na c” mamy cztery zdania rozstrzygalne SAT-em
   (c = 7, 6, 5, 4 ⇔ R(5,5) = 43, 44, 45, 46). Udowodnione w Lean są przypadki skrajne (c = 7, c = 4).
3. **Most do pięciokątów.** c = 7 jest równoważne BlocksFourPent, więc dowód R(5,5) = 43 można szukać
   w mniejszej przestrzeni (43-kolorowania z czterema rozłącznymi pięciokątami).
4. **Przejrzystość.** Każde twierdzenie mówi wprost, na czym stoi; nic nie jest ukryte w aksjomatach.

## 5. Czy da się ustalić, które c jest właściwe (4 czy 7)?

**Nie z samych wzorów.** `charge_seven_iff` i `charge_four_iff` pokazują, że ustalenie c jest równoważne
ustaleniu R(5,5). Wzór, który by to robił bez kolorowań, byłby dowodem R(5,5), a żadna z około 11 mln
prostych formuł nie odtworzyła nawet 9 znanych ładunków (`research/claude/reszty/`).

Na co wskazują dane (to **przesłanki, nie dowód**):

* McKay i Radziszowski przypuszczają, że 656 grafów (5,5,42) to wszystkie, a żaden z nich nie daje się
  rozszerzyć do 43. Jeśli to prawda, R(5,5) = 43 i c = 7.
* Nasze przebiegi: 40+2 rozszerzenia nie dały nic spoza katalogu (1 002 454 rozszerzenia);
  15 929 losowych „zegarów częściowych” dla n = 43 nie dało ani jednego kolorowania, a dla n = 42
  ta sama metoda znalazła graf z katalogu; cyrkulanty kończą się na 41 (DRAT dla 42–48).
* Ciekawostka: c(4,5) = 7, więc c(5,5) = 7 oznaczałoby ten sam ładunek na dwóch kolejnych poziomach.
  To obserwacja, nie prawo.

Wszystkie te przesłanki wskazują na c = 7, ale żadna nie wyklucza c = 4, 5, 6.

## 6. Gdzie można stosować

* **Inne liczby Ramseya.** `Rval`, `rval_le`, `rval_gt` i schemat „wartość ładunku ⇔ zdanie o
  kolorowaniach” działają dla każdej pary. Np. c(4,6) = R(3,6) + R(4,5) − R(4,6) = 43 − R(4,6),
  przy 36 ≤ R(4,6) ≤ 40 daje c(4,6) ∈ [3, 7].
* **Formalizacja przyszłych wyników.** Gdy ktoś rozstrzygnie R(5,5) komputerowo, wystarczy podać
  `Ramsey 5 5 r` i świadka dla r − 1; reszta (ładunek, most do wzoru) jest już w Lean.
* **Dydaktyka.** Tożsamość F = W − Q c pokazuje, skąd bierze się C(s+t−2, s−1) jako górna granica i ile
  „zjadają” poszczególne ładunki.

## 7. Pomiary (poza Lean, odtwarzane przez `odtworz.yml`)

| Pomiar | Wynik | Pochodzenie |
|---|---|---|
| Miękkie krawędzie (zmiana koloru jednej krawędzi zachowuje graf) | (3,8): 289 z 477 142 grafów bez żadnej; (4,5): 104 z 352 366; (5,5): każdy z 328 ma 2–8 | [nasze] |
| Tolerancja na losowe zmiany („Lindemann”) | 97–100% grafów brzegowych pęka przy pierwszej zmianie | [nasze] pomiar; pojęcie to znane w fizyce CSP „zamrożenie” / rozwiązania izolowane (Zdeborová–Mézard 2008), zob. `research/claude/LITERATURA_FIZYKA.md` na gałęzi `claude/krzywa-przezycia` |
| Funkcja podziału R(3,3) | najbliższe zero: 3 → 1 → 0,049 → 0 przy n = 6 | [nasze] analogia Lee–Yanga; ilustracja, nie twierdzenie |
| Prawo widma (statystyka r odstępów wartości własnych) | grafy brzegowe bardziej uporządkowane niż losowe | [nasze] |
| Cyrkulanty (5,5) | istnieją dla 40, 41; brak dla 42–48 (DRAT) | [klocek] przeliczony |

Najbliższe prace z fizyki: Wouters i in. (2022) traktują dolne granice Ramseya jako szukanie stanu
podstawowego; Wiesmann (2026) bada zera typu Lee–Yanga przy liczeniu grafów o kolorowanych krawędziach
(model Isinga, nie zakazane kliki). Połączenia „zera funkcji podziału Ramseya + kryterium Lindemanna”
nie znaleźliśmy, ale przegląd był krótki.

## 8. Jak sprawdzić samodzielnie

```
cd lean
lake build                       # buduje wszystko (toolchain z lean-toolchain)
lake env lean Sprawdz.lean       # aksjomaty każdego twierdzenia
```

Albo w zakładce Actions repozytorium: workflow `lean` (Run workflow).

## 9. Literatura

* P. Erdős, G. Szekeres, A combinatorial problem in geometry, Compositio Math. 2 (1935).
* R. E. Greenwood, A. M. Gleason, Combinatorial relations and chromatic graphs, Canad. J. Math. 7 (1955).
* A. W. Goodman, On sets of acquaintances and strangers at any party, Amer. Math. Monthly 66 (1959).
* G. Exoo, A lower bound for R(5,5), J. Graph Theory 13 (1989).
* B. D. McKay, S. P. Radziszowski, R(4,5) = 25, J. Graph Theory 19 (1995).
* B. D. McKay, S. P. Radziszowski, Subgraph counting identities and Ramsey numbers, JCTB 69 (1997).
* V. Angeltveit, B. D. McKay, R(5,5) ≤ 46, arXiv:2409.15709 (2024).
* T. Gauthier, C. E. Brown, A formal proof of R(4,5) = 25, ITP 2024, arXiv:2404.01761.
* Kejriwal, Small Ramsey numbers in Lean, arXiv:2612.04412.
* S. P. Radziszowski, Small Ramsey Numbers, Electronic J. Combin., Dynamic Survey DS1.
* J. Goedgebeur, S. P. Radziszowski, New computational upper bounds for Ramsey numbers R(3,k), EJC 20 (2013);
  G. Brinkmann, J. Goedgebeur, (3,8,27): pełny katalog (2012).
* J. Wouters, A. Giotis, R. Kang, D. Schuricht, L. Fritz, Lower bounds for Ramsey numbers as a statistical
  physics problem, arXiv:2112.11426 (2022).
* M. Wiesmann, Lee–Yang phenomena in edge-coloured graph counting, arXiv:2601.02525 (2026).
* Dane: B. McKay, users.cecs.anu.edu.au/~bdm/data/ramsey.html; narzędzia: CaDiCaL (A. Biere), drat-trim (M. Heule).
