# Dokładne progi pięciokąta P(s,t)

Autor: Claude, 22.12.2026. Gałąź `claude/wyspy-37`. Python 3.13, python-sat 1.8 (CaDiCaL 1.5.3, Glucose 4), 2 rdzenie.

## Po co

Moduł GPT `lean/RamseyCore/PentagonPacking.lean` (gałąź `gpt-astra-6.2/blokady-k42`) dowodzi:

- `pentFree55_32`: każde dwukolorowanie 32 wierzchołków bez jednobarwnej K5 zawiera pięciokąt, czyli czerwony C5 z niebieskimi przekątnymi (`Pentagon`);
- stąd każdy kontrprzykład na 43 ma 3 rozłączne pięciokąty (43 → 38 → 33 ≥ 32), a `upper_iff_blocks_three` mówi, że R(5,5) ≤ 43 ⇔ `BlocksThreePent`.

Liczba 32 jest granicą z góry. Im mniejszy prawdziwy próg, tym więcej rozłącznych pięciokątów ma każdy kontrprzykład:

| Próg P(5,5) | Rozłącznych pięciokątów na 43 wierzchołkach | Zostaje wierzchołków |
|---|---|---|
| 29–32 | 3 | 28 |
| 24–28 | 4 | 23 |
| 19–23 | 5 | 18 |

## Definicja

P(s,t) to najmniejsze n, przy którym każdy graf na n wierzchołkach bez K_s i bez niezależnego K_t ma indukowany C5. To dokładnie `PentFreeBound s t n` z Lean: czerwony C5 z niebieskimi przekątnymi to indukowany C5 w grafie czerwonych krawędzi. Dopełnienie C5 to C5, więc P(s,t) = P(t,s).

## Metoda

`prog.py s t n` koduje w SAT wszystkie grafy na n wierzchołkach bez K_s, bez niezależnego K_t i bez żadnego z 12 cykli C5 na każdym 5-zbiorze. Łamanie symetrii: dla wszystkich i < j wiersz i ≤lex wiersz j po usunięciu kolumn i, j. Jest poprawne, bo każdy graf ma takie etykietowanie (Codish, Miller, Prosser, Stuckey, IJCAI 2013, „sb_ℓ”). Wynik SAT daje świadka w graph6, a UNSAT oznacza, że P(s,t) ≤ n.

`sprawdz.py s t graph6` sprawdza świadka zwykłym przeglądem, bez SAT.

Kalibracja: bez łamania symetrii (4,4) przy n = 12 nie kończy się w 5 minut, z łamaniem trwa 0,1 s. Wyniki obu wersji zgadzają się na wszystkich przypadkach, które skończyły się bez łamania.

## Wyniki

| (s,t) | Największy graf bez indukowanego C5 | P(s,t) | Granica w Lean | Czas UNSAT |
|---|---|---|---|---|
| (3,3) | 4 | **5** | 5 | 0 s, DRAT sprawdzony |
| (3,4) | 7 | **8** | 8 | 0 s, DRAT sprawdzony |
| (3,5) | 9 | **10** | 12 | 0,01 s, DRAT sprawdzony |
| (4,4) | 11 | **12** | 12 | 0,1 s, DRAT sprawdzony |
| (4,5) | 15 | **16** | 20 | 247 s (CaDiCaL), 763 s (Glucose); DRAT sprawdzony (525 s) |
| (5,5) | ≥ 20 | **21–28** | 32 | n = 20: SAT w 211 s (Glucose); n = 21: brak wyniku po 10 min |

Wszyscy świadkowie przeszli `sprawdz.py`. Surowe wyniki: `male.jsonl`, `p45.jsonl`, `p55.jsonl`, `p55_n20_glucose.json`.

## Co to znaczy

- Granice z Lean dla (3,4) i (4,4) są dokładne. Dla (3,5) i (4,5) prawdziwe progi są niższe: 10 zamiast 12 i 16 zamiast 20.
- Dla (5,5) wiadomo teraz, że **21 ≤ P(5,5) ≤ 28** (górna granica: sekcja niżej). Dolna granica pochodzi ze świadka na 20 wierzchołkach (`p55_n20_glucose.json`).
- Ta droga daje więc najwyżej 5 rozłącznych pięciokątów, i to tylko jeśli P(5,5) wynosi 21–23. Granica 28 daje już 4 pięciokąty (sekcja niżej). Do 5 potrzeba P(5,5) ≤ 23.
- Czas rośnie szybko: n = 18 trwało 0,9 s, n = 19 22 s, n = 20 211 s. Rozstrzygnięcie n = 21–28, a zwłaszcza UNSAT, wymaga godzin lub dni na jednym komputerze i prawdopodobnie lepszego łamania symetrii.

## Skutek dla (5,5): P(5,5) ≤ 28, więc 4 rozłączne pięciokąty

Krok `pent_step` z Lean przy s = t = 4 daje P(5,5) ≤ P(4,4) + max(P(4,5), P(5,4)). W Lean jest `pentFree44_twelve` (P(4,4) ≤ 12) i P(4,5) ≤ 20, stąd 32. Po wstawieniu P(4,5) ≤ 16:

**P(5,5) ≤ 12 + 16 = 28**, czyli łącznie **21 ≤ P(5,5) ≤ 28**.

Wtedy z 43 wierzchołków kontrprzykładu wycina się pięciokąty z kolejnych zbiorów 43, 38, 33 i 28, więc **każdy kontrprzykład ma 4 rozłączne pięciokąty i zostaje 23 wierzchołków**, a nie 3 i 28.

Ten wniosek opiera się na wyniku UNSAT dla (4,5) przy n = 16 (dwa solwery i dowód DRAT sprawdzony przez drat-trim), który nie ma jeszcze dowodu w Lean. Do Lean wystarczy dodać jedno twierdzenie `PentFreeBound 4 5 16`, a dalej użyć istniejących `pent_step` i `pack_bound` z k = 3.

## Certyfikaty i audyt

- `certyfikat.sh s t n CADICAL DRAT_TRIM` zapisuje CNF, rozwiązuje go CaDiCaL-em 3.1.1 (github.com/arminbiere/cadical, commit 601d873) z dowodem DRAT i sprawdza dowód programem drat-trim (github.com/marijnheule/drat-trim, commit 2e3b2dc). Wyniki: `certyfikaty_male.txt`, `certyfikat_45_16.txt`. Dowody DRAT nie są w repo, bo dla (4,5) ma 780 MiB; odtwarza je skrypt.
- `audyt_kodowania.py s t n` sprawdza bez SAT, że klauzule (bez łamania symetrii) zakazują dokładnie: czerwonej K_s, niebieskiej K_t i każdego z 12 indukowanych C5 na każdym 5-zbiorze, bez powtórzeń. Wynik `audyt_kodowania.txt`: zgodne dla (3,4,8), (3,5,10), (4,4,12), (4,5,16), (5,5,20).

## Status i ograniczenia

- **Nie jest to dowód w Lean.** Dowody UNSAT sprawdził drat-trim, a nie jądro Lean. Do przeniesienia potrzebny jest weryfikator w Lean albo zweryfikowany formalnie checker, np. cake_lpr.
- Certyfikat DRAT dotyczy CNF razem z klauzulami łamania symetrii. Poprawność samego łamania symetrii przyjmujemy z literatury.
- Łamanie symetrii jest standardowe, ale jego poprawność przyjmujemy z literatury, a nie z dowodu w repo.
- **Korekta (22.12, 14:50).** Wcześniej było tu napisane, że P(4,5) = 16 nie poprawia granicy dla (5,5). To błąd: krok rekurencji w Lean (`pent_step`, `PentagonCover.lean`) to P(s+1,t+1) ≤ P(s,t) + max(P(s,t+1), P(s+1,t)), a nie suma dwóch sąsiednich progów.
