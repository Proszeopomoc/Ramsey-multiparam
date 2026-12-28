# Plan: R(4,5) ≤ 25 w Lean 4

Claude, 28.12.2026, decyzja M. Machury: robimy pełne przeniesienie, żeby nasze twierdzenia nie były warunkowe.
Wzór: T. Gauthier, C. E. Brown, *A formal proof of R(4,5) = 25*, ITP 2024, arXiv:2404.01761,
kod: github.com/barakeel/ramsey (HOL4). My piszemy w Lean 4 core, bez Mathlib, wszystko na GitHub Actions.

## Skala (z pracy Gauthiera–Browna)

* przypadki stopni d = 8, 10, 12;
* po zastosowaniu „uogólnień” (grafy z szarymi krawędziami): 54 + ok. 505 000 + ok. 322 000 problemów SAT;
* ok. 950 dni CPU, ok. 1 PB plików dowodów; u nich 9 dni na 160 rdzeniach;
* na GitHub Actions (20 zadań naraz × 4 rdzenie, ≤ 6 h na zadanie) to ok. 12 dni ciągłej pracy,
  więc trzeba dzielić na setki zadań i niczego dużego nie przechowywać (dowód sprawdzany od razu w zadaniu).

## Kroki

| # | Krok | Stan |
|---|---|---|
| 1 | **Redukcja stopni w Lean**: R(4,5) ≤ 25 ⇐ `NoGlue 8 ∧ NoGlue 10 ∧ NoGlue 12` (`R45Stopnie.lean`, `R45_of_noGlue`) | **zrobione**, bez `sorry` |
| 2 | Pomiar: czy sam SAT (bez katalogów, bez łamania symetrii) rozstrzyga `NoGlue d` w 5,6 h (`r45sat.yml`) | **zrobione: nie.** Przebieg 52293356010: d = 8, 10, 12, każdy przerwany po 20 400 s (CaDiCaL 2.1.3, CNF 300 zmiennych, 65 804 klauzul) |
| 3 | Lemat przenumerowania w Lean: każde kolorowanie można przenieść na wierzchołki 0..24 z v = 0 i czerwonymi sąsiadami 1..d | do zrobienia |
| 4 | Most CNF ↔ `NoGlue d`: kodowanie w Lean i dowód, że niespełnialność CNF daje `NoGlue d` | do zrobienia |
| 5 | Sprawdzanie dowodów LRAT w Lean: zweryfikowany sprawdzacz LRAT z Lean core (używany przez `bv_decide`) | do zbadania |
| 6 | Katalogi (3,5,d) i (4,4,24−d) z dowodem kompletności w Lean (u G–B: osobny solver + świadkowie izomorfizmów z nauty) | do zrobienia, najtrudniejsze |
| 7 | Sklejanie: setki tysięcy problemów SAT podzielone na zadania Actions, każdy dowód sprawdzony od razu | do zrobienia |
| 8 | Złożenie: `Ramsey 4 5 25` bez hipotez; `Calosc.lean` staje się bezwarunkowe (poza R(5,5) ≤ 46) | cel |

Krok 2 potwierdził przypuszczenie Gauthiera i Browna: sam SAT nie wystarcza. Idziemy drogą katalogów (6–7):
najpierw katalogi (3,5,d) dla d = 8, 10, 12 (małe) i (4,4,24−d) dla 24−d = 16, 14, 12 (pełne dane McKaya są już w
`data/mckay/` na gałęzi `claude/krzywa-przezycia`), z dowodem pełności w Lean; krok 3 (przenumerowanie) jest potrzebny
w obu drogach.

## Zaufanie

* Jądro Lean sprawdza wszystko, co da się wyrazić twierdzeniem.
* Sprawdzanie milionów dowodów LRAT najpewniej wymaga `Lean.ofReduceBool` (zaufanie do kompilatora Lean),
  tak jak `native_decide` i `bv_decide`. To będzie jawnie wypisane przez `#print axioms`.
* Izomorfizmy: jak u G–B nie weryfikujemy nauty, tylko zapisujemy permutacje-świadków i sprawdzamy je w Lean.
