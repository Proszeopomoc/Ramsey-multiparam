# Mapa dowodu R(5,5) ≤ 43 — stan 31.12.2026

Jeden dokument, żeby równoległe wątki się nie pomieszały. Każde zdanie jest **udowodnione w Lean** (✅),
**otwarte** (⬜) albo **pomiarem** (📏). Pomiar nie jest dowodem.

## 1. Drzewo logiczne (wszystko poniżej ✅, chyba że oznaczone ⬜)

```
R(5,5) ≤ 43
 └─ redukcja_czworka_parzysta (ParzystyStopien)  ← obecna postać od 1.01.2027: DWA otwarte zdania
     ├─ R(4,5) = 25        — parametr (twierdzenie z literatury: McKay–Radziszowski 1995)
     ├─ R(4,4) = 18, R(3,5) = 14, R(3,4) = 9 — ✅ udowodnione w Lean (Exact), bez native_decide
     ├─ stopień 21         — ✅ zamknięty parzystością (Stopien21.brak21: 43·21 = 903 nieparzyste)
     ├─ stopień 24 w K43   — ✅ sprowadzony do PrzypadekII (Czworka.brak43_24_z_czworki)
     ├─ ⬜ PrzypadekII      — K42, v stopnia 24, |B| = 17, B zawiera czerwoną K4        → niemożliwe?   [„temat 17”]
     ├─ stopień 23         — ✅ niepotrzebny: 43 jest nieparzyste, więc istnieje wierzchołek PARZYSTEGO stopnia (ParzystyStopien.istnieje_parzysty)
     └─ ⬜ BrakStopnia43 22 — K43, v stopnia 22 (warstwy 20/21/22 wolno zakładać tylko razem z Brak23Twardy) → niemożliwe?
```
Poprawka (GPT, 31.12): `kaskada42_23` wymaga `BrakStopnia42 24`, a PrzypadekII daje tylko `BrakStopnia43 24` — dlatego kaskada idzie w K43.
`redukcja_czworka` (z `BrakStopnia42 23` bez twardości) pozostaje prawdziwa, ale jej zdanie o stopniu 23 nie dostaje twardości.
Równoważne / pomocnicze postaci tej samej redukcji (nie mieszać — każda jest osobnym twierdzeniem):
| twierdzenie | moduł | założenia |
|---|---|---|
| `redukcja43` | Redukcja43 | Brak43 21, 22, 23, 24 |
| `redukcja42_43` | Redukcja43 | Brak43 21, 22; Brak42 23, 24 |
| `redukcja_parzystosc` | Stopien21 | Brak43 22; Brak42 23, 24 |
| `redukcja_maksymalna` | Maksymalne | BrakTwardego43 22, 23, 24 (tylko kolorowania ze wszystkimi niebieskimi twardymi) |
| `redukcja_czworka` | Czworka | PrzypadekII; Brak42 23; Brak43 22 |
| `redukcja_czworka_43` | Kaskada43 | PrzypadekII; Brak23Twardy (K43); Brak43 22 |
| **`redukcja_czworka_parzysta`** | ParzystyStopien | **PrzypadekII; Brak43 22** |
| `redukcja_parzysty` | ParzystyStopien | Brak43 22, 24 |
| `pusty_iff` | Zbiory | R(5,5) ≤ 43 ⇔ Dobre 43 = ∅ (algebra zbiorów) |

## 2. Narzędzia udowodnione dla trzech otwartych zdań

| narzędzie | moduł | działa dla |
|---|---|---|
| twardość niebieskich przy v | Deficyt (`twarda_niebieska_przy_pelnym_czerwonym`) | stopień 24 |
| kolorowanie maksymalne: wszystkie niebieskie twarde | Maksymalne (`istnieje_maksymalne`) | wszystkie trzy (WLOG) |
| kaskada: wykluczony k+1 ⇒ niebieskie przy k twarde | Kaskada (`kaskada43_niebieska`), Kaskada43 (`twarde_23_z_II`) | 23 w K43 (po PrzypadekII), 22 (po 23) — `kaskada42_23` tylko przy `BrakStopnia42 24` |
| warstwy 20/21/22, most 20–22 twardy | Kaskada (`warstwy_20_22`, `most_20_22`) | 22 |
| świadek twardości (czerwony trójkąt w A) | Swiadek, Maksymalne (`swiadek_z_twardosci`) | wszystkie |
| pojemność trójkąta ≤ 3, sprzeczność pary | Swiadek | wszystkie |
| czerwona K4 Q w B, tabela przecięć, S₁∩S₂∩S₃∩S₄ = ∅ | Czworka | PrzypadekII |
| każdy x ∈ B: ≤ 13 niebieskich w B, więc ≥ 3 czerwonych (R(3,5) = 14) | Czworka (`niebiescy_w_B`) | PrzypadekII |
| ogólnie, każde piętro: < R(s, r) niebieskich w B (`pietro55`: < 14, `pietro45`: < 9) | Czworka (`niebiescy_w_B_ogolnie`) | wszystkie |
| pokrycie świadków: niebieska klika X ⊆ B, H trafia wszystkich jej świadków ⇒ |A| + |X| ≤ 24 + |H| (z R(4,5) = 25) | Pokrycie (`pokrycie_swiadkow`, `pokrycie24`) | 24 (i ogólnie) — piętro niżej ciasne, samo nie wyklucza |
| prawo zastępowania: zbiór bez czerwonej K4 ma ≤ 24 wierzch.; bez czerwonej i niebieskiej K4 ≤ 17 | Pokrycie (`zastepowanie`, `zastepowanie44`) | matka praw pokrycia; kandydaci (a)–(d) w preprincie |
| pokrycie po stronie B: H trafia czerwone K4 w B, Z ⊆ A czyste ⇒ |B| + |Z| ≤ 17 + |H| (R(4,4) = 18) | Pokrycie (`pokrycie_B`) | 24 (|Z| ≤ |H|); 📏 piętro niżej zawsze z równością (1034/1034); (5,5,42) st. 22, cały katalog 3780 wierzch.: luz ≥ 2 (3: 3524, 4: 250, 2: 6), nigdy 17; źródło zapasu: β(B) ∈ {13,14} na wszystkich 27 552 wierzchołkach (hipoteza C1: brak grafu (4,4) na ≥ 15 wierzch. w niebieskim sąsiedztwie) |
| β(B) ≤ 14 w znanym katalogu: każde 15 wierzch. niebieskiego sąsiedztwa zawiera czerwoną K4 | Beta656 (`beta656`, `brak_ok`; native_decide) | ✅ dla 656 kolorowań; ⬜ `HipotezaC1` — to samo dla każdego dobrego K42 |
| atak na C1: maksymalny kontrprzykład, dwóch rozłącznych świadków T₁ ⊆ A, T₂ ⊆ S, niebieskie skojarzenie T₁–T₂ (prawo GPT) | DwaSwiadki (`istnieje_maks_C1`, `dwa_swiadki`, `niebieskie_skojarzenie`, `skojarzenie_3x3`) | C1 (⬜ dalej: liczenie zgodnych par świadków z pojemnością ≤ 3) |
| katalog (4,4,15/16/17) w Lean; 634 z 640 grafów (4,4,15) nierozszerzalnych (sprawdzenie z dowodem poprawności) | R44 (`nierozsz_ok`, `r44_15_nierozsz`) | C1: drugi świadek wymuszony dla 634 klas |
| wymuszone pokrycie: niebieska klika X (k), wierzchołki A niebieskie do X < R(4, 5−k) ⇒ pokrycie ≥ 21/16/7; pokrycie wewnątrz B (prawa GPT) | Pokrycie2 (`pokrycie_kliki`, `pokrycie_wewnatrz_B`) | C1, wyklucza przekrojowe niebieskie K5 |
| algebra A × S: |A| = 24, |S| = 15 bez czerwonej K4 ⇒ ≥ 126 z 360 krawędzi A–S czerwonych (wyprowadzenie GPT; formalizacja od grafu) | C1Algebra (`c1_126`, `kolumna_7`, `para_16`, `stopien_S`, `wiersz_3`, `suma_par`) | C1 (✅ 127: C1Algebra127 `c1_127`, `wiersz_2`; ⬜ niezależna górna granica P) |
| C1 na K43 i pokrycia (warunkowo, spostrzeżenie GPT): C1(K42) ⇒ C1(K43); τ(B) ≥ |B| − 14 (st. 24/23/22/21: ≥ 4/5/6/7); |B| ≥ 19 ⇒ dwie rozłączne czerwone K4 w B | C1Kaskada (`c1_43`, `c1_pokrycie`, `c1_dwie_rozlaczne`) | Kaskada43 (⬜ od C1 do wykluczenia stopni potrzebne dalsze twierdzenia) |
| strona czerwona: czerwona klika X ⊆ B (k) ⇒ wierzchołki A czerwone do X < R(5−k,5): para ≤ 13, trójkąt ≤ 4; drugi moment Σk(k−1) ≤ (c−1)Σk | C1Moment (`pokrycie_czerwone`, `drugi_moment`) | C1 (spełnione średnio — potrzebne sprzężenie przez A) |
| globalna tożsamość zliczająca m = 2 (McKay–Radziszowski 1997): Σ2e(F⁻) + 2Σd² = nΣd + Σ2e(F⁺); 📏 (4,5,24): e 116..132, t 120..176 | Tozsamosc (`tozsamosc2`), research/claude/tabele | stopień 24 w K43 (sama nie wystarczy: symetria d ↔ 42 − d; ⬜ m = 3, 4) |
| 📏 most arytmetyczny małe → duże (53144947200): dokładnie R(3,3), R(3,4), R(3,5), R(4,4); dalej tylko granice (R(4,5) ≤ 30, R(5,5) ≤ 50 przy znanych mniejszych); przeciek przy luzie 0: (3,6) n=18, (5,5) n=49 | research/claude/most | ⬜ rząd m = 3, 4 (trójkąty, K4) |
| tablica suma − parzystość dla wszystkich (s,t): R(s,t) ≤ tab; kara dokładnie na polach s+t nieparzyste (szachownica) | Szachownica (`ramsey_tab`, `tab_parzystosc`, `kara_szachownica`) | R(s,t) ogólnie (⬜ brakująca kara: 1 dla (3,6), 6 dla (4,5), 16–19 dla (5,5)) |
| tabela jako macierz Grama (pomysł GPT na podstawie przemyśleń M. Machury i wyników tej pracy): Gram ⇒ x ≥ 43; Gram i x = 43 ⇒ 2R(5,t) = 4 − 11t + 8R(3,t) + R(4,t) | Gram (`gram_dolna`, `gram_43_wiersz5`, `gram_43_granica`, `rzad4_sprzeczny_66`, `gram_szosty_wymiar`, `rzad_4`, `rzad_5`, `rzad_5_kolumna`, `rzad_6_bez_przekatnej`, `nadwyzka_4`, `nadwyzka_5`, `gram_43_R66`, `rzad_6_co_najmniej_5`) | że tabela jest macierzą Grama (⬜ hipoteza; dla wszystkich t nie da się jej pogodzić z x = 43, bo R(4,t) rośnie szybciej niż R(3,t)) |
| wzorzec blokujący 43. wierzchołek (certyfikat: GPT na podstawie przemyśleń M. Machury i wyników tej pracy): musi zawierać przy każdym wierzchołku czerwoną i niebieską K4; 📏 dwa wzorce (522 i 546 z 861 krawędzi) obejmują wszystkie 656 grafów, a ich dobre uzupełnienia to wyłącznie grafy katalogu | Wzorzec (`blizniak`, `wzorzec_obejmuje`), research/claude/wzorce | pełność 656 (⬜: że każdy dobry K42 zawiera jeden z dwóch wzorców) |
| przepływ luzu: luz czerwony + luz niebieski = luz komórki + kara pola; pełny jednokolorowy trójkąt (4 wspólnych sąsiadów w swoim kolorze) nie mieści się w sąsiedztwie nowego wierzchołka w tym kolorze; 📏 same pełne trójkąty blokują rozszerzenie wszystkich 656 grafów | Przeplyw (`przeplyw_luzu`, `pelny_trojkat`, `pelne_z_czworek`, `kara_przedzial`, `kary_wyprowadzone`), research/claude/przeplyw | zagadka 42 (⬜: w każdym dobrym K42 pełnych trójkątów nie da się rozdzielić na dwie strony) |
| **prawo liczb** (pomysł M. Machury: liczyć na liczbach): R(s,t) ≤ n z czterech liczb tabeli i nierówności n·d + d(a−1) < m(m−b) + 2d²; wersja z tabelami krawędzi; R(4,5) ≤ 30 bez założeń, ≤ 28 z `Tabela44` | PrawoLiczb (`prawo_liczb`, `prawo_tabel`, `prawo_55`, `R45_le_30`, `R45_le_28`, `R45_27_jeden_przypadek`, `filtr`) | R(5,5) ≤ n, gdy znane są ostre granice liczby krawędzi w (4,5,m) (⬜; 📏 znane E(4,5,20..24) = 100, 107, 114, 122, 132 przekraczają próg o 5 na wierzchołek przy 46, 8 przy 45, ≥ 14 przy 43; metoda filtra: Angeltveit–McKay 2024) |
| przyczyna sklejania nr 1 w (4,5): do grafu Paleya P17 nie da się dokleić niebieskiej czwórki; 📏 dla (4,4,16) blokują wzorce na 5–7 wierzchołkach, obejmują wszystkie 313 grafów (3,5,10) | Sklejanie17 (`paley17_bez_niebieskiej_czworki`, `sklejanie_17`; bv_decide), research/claude/sklejanie45 | wzór dla (5,5) przy 43–45 (⬜: odpowiednie wzorce dla B typu (5,4)) |
| 📏 f(s,t,n) = minimum zakazanych klik (53146712755): ścisłe małe wartości; f(3,t,n) ≤ suma C(n_i,3) po t−1 klikach, w szukaniu równość daleko za R, największa różnica przy R | research/claude/fmin | ⬜ dowód równości od ustalonego n |
| 📏 pilot SAT stopień 24 w K43 (53066943647): A z (4,5,24) ustalone, B zmienne — 13 prób i kontrola timeout 5 h; pełny przebieg nie uruchomiony | research/claude/zbiory (`k43_st24.py`, `wyniki_k43_st24.txt`) | stopień 24 w K43 (⬜) |
| odległość profili (GPT): Σ D = 2Σ d_R d_B, parzystość; w dobrym K43 ∃ u ≠ v, D(u,v) ≥ 22 ⇒ dobre K42 z przebudową ≥ 22 krawędzi przy wierzchołku; 📏 hipoteza L* ≤ 21 OBALONA (znane grafy 41, 255, 256: 25, 22, 22); poprawnie: w K41 profile o odległości ≥ 22 niezgodne (⇔ R(5,5) = 43) | ProfilD (`suma_D`, `parzystosc_D`, `para_D22`, `przebudowa`, `wymuszona_przebudowa`), research/claude/tabele | R(5,5) = 43 (⬜ niezgodność dalekich profili) |
| 📏 domkniętość 656 (znane: Lieby–McKay 2014, niepubl., mocniej — wspólne 37 wierzchołków): wszystkie 4724 dobre przebudowy wierzchołka znanych grafów leżą w katalogu (344 klasy, 0 poza); Δ trójkątów przy v ∈ [−4, 4] | research/claude/tabele (`domkniecie656.py`, `sprawdz_k5.py`) | pełność 656 (⬜ tylko lokalnie; ⬜ Lean: certyfikaty izomorfizmu + pełność wyliczenia profili) |
| 📏 SAT dla C1: pilot 53048275419 — wszystkie 10 zadań timeout 90 min, także kontrola (nierozstrzygnięte); sklejanie ustalonych A (4,5,24) × S (4,4,15): 360 zmiennych, > 100–200 s (nierozstrzygnięte); c1_sklej2 z prawami jako licznościami (53063654373): kontrola SAT 1 s, 16 par 24×15 timeout 5 h. Lokalne prawa obu kolorów spełnione średnio przez macierz 1/2 ⇒ potrzebne sprzężenie przez kolorowanie A | research/claude/zbiory (`c1_sat.py`, `c1_sklej.py`, `wyniki_c1_sat.txt`) | C1 (⬜) |
| deficyty a+b = 7 (K42), a+b = 6 (K43) | Deficyt | wszystkie |
| lemat o uściskach dłoni | Stopien21 | wszystkie |

## 3. Wątki równoległe — gdzie co leży

| wątek | gałąź / miejsce | stan |
|---|---|---|
| **A. Lean + preprint** | `claude/lean-pieciokaty`: `lean/RamseyCore/*.lean`, `preprint/*.tex` | moduły wyżej, CI „lean” zielone |
| **B. SAT dla 17** (sklejanie) | `claude/krzywa-przezycia`: `research/claude/zbiory/sklejanie24.py`, `sklejanie_k4.py`, workflowy `sklejanie24`, `sklejanie_k4` | v1: limit (kontrola SAT 13 min); v2 (łamanie symetrii): wszystko limit; v3 (świadkowie): kontrola SAT 146 s, stopień 24 limit; v4 (czerwona K4 w B + świadkowie): kontrola SAT 174 s, stopień 24 limit; v5 (+ klauzule pokrycia, prawo GPT): kontrola SAT 378 s, stopień 24 limit — żadna wersja v1–v5 nie daje UNSAT w 90 min |
| **C. Laboratorium praw** | `claude/krzywa-przezycia`: `research/claude/swiadkowie/`, workflow `profile_lab` | 📏 odpowiednik stopnia 24 istnieje w (4,5,24) — prawo musi odróżniać piętra; 📏 gęstość zgodnych par profili NIE jest prawem (kontrola: stopień 22 istnieje przy 4,6% i ≥ 5 wymaganych czerwonych); otwarte: łączna zgodność 17 profili |
| **D. Katalog 656 / lód–woda** | `claude/krzywa-przezycia`: `research/claude/luz/`, `zbiory/` | zakończone pomiary, w preprincie |

Zasady (bez zmian): `main` zmienia tylko M. Machura; plików GPT (`gpt-*`, „GPT Astra”) nie ruszamy; każdy wynik od razu do Lean / preprintu / repo;
pełne uruchomienie 352 366 instancji tylko za zgodą.

- **Pełna krawędź** (`PelnaKrawedz.lean`, 1.01.2027): `ProgKrawedzi m` ⇒ dobre K43 bez pełnego trójkąta ma każdy stopień między 43−m a m−1 (`bez_pelnego_prawie_regularne`). Próg wynosi 23 (obliczeniowo, SAT bez certyfikatów: 136 z 136 przypadków; dla 22 jest kontrprzykład), więc przy tym założeniu zostają tylko stopnie 20, 21, 22. Pełna krawędź to w literaturze książka B₄.

- **Każde dobre K43 ma pełny trójkąt** (`PelnyTrojkat43.lean`, 2.01.2027): `K43_ma_pelny_trojkat` z założeń `ProgKrawedzi 23` (136/136 SAT) i `MaloKrawedzi` (bez pełnej krawędzi: ≤ 99 krawędzi przy 21, ≤ 100 przy 20 i 22 wierzchołkach; workflow `emax_bez`, 93 przypadki, W TRAKCIE). Szukanie losowe znajduje najwyżej 87, 93, 94.

- **Zakazane układy 0/1** (`Zakazy43.lean`, pomysł M. Machury, 2.01.2027): `brak_cyklicznego_K43`, 231 zakazów z 11 rodzin wyklucza wszystkie ciągi grafów cyklicznych na 43 wierzchołkach (bv_decide). Tylko grafy cykliczne.

- **Warstwy tabeli** (`Warstwy5.lean`, hipoteza M. Machury, 2.01.2027): `tabela_z_wektorow` (pięć wektorów całkowitych), `suma_kwadratow` (piąty kwadrat ma współczynnik x−43), `skok_przy_6`. Opis tabeli z założonym 43, nie dowód.

- **Kryterium 22** (`Kryterium22.lean`, GPT na podstawie pomysłu M. Machury; 2.01.2027): `kryterium22_daje_43`: `Kryterium22` ⇒ R(5,5) ≤ 43. Samo `Kryterium22` jest OTWARTE (zachodzi w 656 znanych kolorowaniach). Ostrzeżenie: odpowiednik sumy limitów w (4,5) zawodzi na 6321 z 352 366 grafów.

## 4. Następne kroki
1. ✅ v3 i v4 zebrane: kodowania poprawne (kontrole SAT), stopień 24 nierozstrzygnięty w 90 min. Dalej: podział przypadków przez prawa (np. położenie Q względem A), nie dłuższe liczenie.
2. Laboratorium: szukać składnika odróżniającego piętra (przecięcia trójkątów-świadków w A vs krawędzi-świadków w (4,5,24)).
3. Każde nowe prawo: najpierw test w laboratorium (nie może „wykluczać” istniejącego piętra niżej), potem Lean.
