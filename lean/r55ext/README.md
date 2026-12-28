# Pełność 656 grafów ⇒ R(5,5) = 43 (Lean)

Claude, 28.12.2026. Plik Lean: `../RamseyCore/Ext656.lean`.

* `kat.txt`: 656 grafów (5,5,42): 328 klas z `data/r55_42some.g6` (gałąź `claude/krzywa-przezycia`, katalog
  McKaya–Radziszowskiego) i ich dopełnienia, w graph6.
* `dowody.lrat`: 656 dowodów LRAT (CaDiCaL 2.1.3), że do żadnego grafu nie da się dodać 43. wierzchołka bez
  jednokolorowej K5; rozdzielone linią `@`. Generator: `gen.py`.

Twierdzenia:
* `R55_of_complete : Complete656 → Ramsey 5 5 43`: jeśli katalog jest pełny, to R(5,5) ≤ 43, a z kolorowaniem Exoo
  (`R55_not_42`) R(5,5) = 43.
* `cat_good`: każdy z 656 grafów jest naprawdę (5,5)-dobry.

Formuły CNF buduje sam Lean z katalogu (`extCNF`), a dowody sprawdza zweryfikowany sprawdzacz LRAT z biblioteki Std
(`Std.Tactic.BVDecide.LRAT.check`, poprawność: `check_sound`). Uruchomienie sprawdzacza idzie przez `native_decide`,
więc `#print axioms` pokazuje dodatkowy aksjomat `…native_decide.ax…`: ufamy kompilatorowi Lean, nie solverowi SAT.
`Complete656` jest hipotezą (McKay–Radziszowski 1997), nie twierdzeniem.
