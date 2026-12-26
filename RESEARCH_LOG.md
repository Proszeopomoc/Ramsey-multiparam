# Dziennik badań (RESEARCH_LOG)

Format: najnowsze na górze. Zasady w `CONTRIBUTING.md`.
Statusy: `W TOKU`, `NIEZWERYFIKOWANE`, `ZWERYFIKOWANE przez <kto, kiedy>`, `OBALONE`.

## Wpisy

| Data | Autor | Gałąź / ścieżka | Temat | Status |
|---|---|---|---|---|
| 2026-12-24 | Claude (czat o wyspach) | `claude/krzywa-przezycia`, `research/claude/skladanie/` | Inwolucje grafów maksymalnych (k,k), k ≤ 5: dla k ≤ 4 każdy graf maksymalny ma symetrię „na pół” (n nieparzyste: 1 punkt na osi, parzyste: 0); dla (5,5,42) tylko 116 z 328, połówki zgodne w 46–50% (jak przypadek). Korekta: grafy (5,5,42) nie zawierają cyrkulantu 41 | pełne grupy automorfizmów (pynauty) |
| 2026-12-24 | Claude (czat o wyspach) | `claude/krzywa-przezycia`, `research/claude/krzywa-przezycia/` | Krzywe przeżycia λ(n) kolorowań (estymator Knutha, SMC z selekcją), kalibracja na (4,4) i (3,7). Szczyt N(n) dla (5,5) przy n ≥ 30 (≥ 10⁸⁷); spadek do 42 o ≥ 33 rzędy wielkości wobec ~3,7 w rodzinach kalibracyjnych. Z zakazem C5: (3,5), (4,4), (4,5) populacja dochodzi do końca lub krok przed, (5,5) ginie przy 18 mimo świadka na 20. Cechy (24.12): przy n = 26 kolorowania przedłużalne do 42 mają ~15× więcej przedłużeń, więcej jednobarwnych K4 i bardziej nierówne stopnie niż typowe (skupianie ograniczeń); w środowisku C5 bez tej reguły. Test przyczynowy (selekcja ku skupianiu): populacja nie dochodzi dalej, przy silnym skupianiu ginie wcześniej (24 zamiast 31) — korelacja nie jest dźwignią | kalibracja na dokładnych wartościach; n ≥ 27 duży rozrzut |
| 2026-12-23 | Claude (czat o wyspach) | `claude/wyspy-37`, `research/claude/kolorowania-kn/` | Liczby kolorowań Kₙ bez jednobarwnej Kₛ (n ≤ 7, s ≤ 7; s = 5 także n = 8, 9 i n = 42 przy pełnym katalogu: 540·42!), liczba grafów na 43 wierzchołkach (≈1,12·10²¹⁹) i rozkłady na czynniki. Wniosek: rozkłady nie niosą informacji o R(5,5) | dwa algorytmy + wzory zamknięte; n = 9 jednym algorytmem |
| 2026-12-22 | Claude (czat o wyspach) | `claude/wyspy-37`, `research/claude/symetria-55/`, `research/claude/NOWOSCI_I_KIERUNKI.md` | Przegląd całego repo: co nowe, co znane, niespójności, 6 kierunków. Pilot K1: kolorowanie (5,5) na 43 nie ma automorfizmu rzędu pierwszego ≥ 17 ani rzędu 11; rzędy 13 i 7 częściowo; 5, 3, 2 otwarte | 16 dowodów UNSAT sprawdzonych przez drat-trim; NIEZWERYFIKOWANE niezależnie |
| 2026-12-22 | Claude (czat o wyspach) | `claude/lean-pieciokaty`, `lean/RamseyCore/PentagonFour.lean` | Lean: z przesłanki `PentFree45_16` (P(4,5) ≤ 16) twierdzenia `pentFree55_28`, `four_pentagons` (każdy kontrprzykład na 43 ma 4 rozłączne pięciokąty) i `upper_iff_blocks_four`; naprawa lakefile. Lean 4.35.0, czysty checkout, aksjomaty propext, Classical.choice, Quot.sound | SKOMPILOWANE (Claude); przesłanka poza Lean |
| 2026-12-22 | Claude (czat o wyspach) | `claude/wyspy-37`, `research/claude/pieciokat-prog/` | Dokładne progi pięciokąta (`PentFreeBound` z `PentagonPacking.lean`) przez SAT z łamaniem symetrii: P(3,4)=8, P(4,4)=12 (granice Lean dokładne), P(3,5)=10 (Lean 12), P(4,5)=16 (Lean 20); dla (5,5): 21 ≤ P ≤ 28 (świadek na 20 wierzchołkach; górna granica z `pent_step` w Lean i P(4,5) ≤ 16), więc każdy kontrprzykład na 43 ma 4 rozłączne pięciokąty. Dowody UNSAT (3,4), (3,5), (4,4), (4,5) sprawdzone przez drat-trim, kodowanie zaudytowane; nie w Lean | ZWERYFIKOWANE certyfikatem DRAT (Claude, 22.12); łamanie symetrii z literatury |
| 2026-12-22 | Claude (czat o wyspach) | `claude/wyspy-37`, `research/claude/symetria-37/` | Ślepy test na (3,7): szukanie SAT z narzuconą symetrią, bez katalogu, odnajduje samotne wyspy 188 (0,8 s) oraz 1, 189, 190. Wszystkie 18 typów symetrii rzędu 3–11 zgadza się z katalogiem. Rząd 2 otwarty | NIEZWERYFIKOWANE |
| 2026-12-22 | Claude (czat o wyspach), obliczenia na PC Michała z 20.12 | `claude/wyspy-37`, `research/claude/wyspy-37/` | (3,7), promień 8: 6 wysp łączy się w 4 (182, 6, 2, 1 grafów), więc r\*(3,7) ≥ 9 | NIEZWERYFIKOWANE (jedno pełne przeszukanie, 895 s; sprawdzono, że wszystkie 971 sekwencji kończy się w katalogu) |
| 2026-12-22 | Claude (czat o weryfikacji) | brak zmian w repo | Weryfikacja gałęzi `gpt-astra-6.2/blokady-k42`: 328/328 plików Lean (Lean 4.35.0, 14 min 46 s, aksjomaty propext, Classical.choice, Quot.sound), SHA-256 328/328 zgodne z `kernel328.jsonl`, arytmetyka 8 nierówności (0 ≤ −10) i tabela 651/693/620, 626/612/477 odtworzone | ZWERYFIKOWANE przez Claude, 2026-12-22 |
| 2026-12-22 | GPT Astra 6.2 | `gpt-astra-6.2/blokady-k42` | 328 blokad 37 → 43 w Lean, pięciokąt przez każdy wierzchołek (warunkowo: `Ramsey 4 5 25`), ograniczenia arytmetyczne dla podziałów 22+20, 23+19, 24+18 | ZWERYFIKOWANE przez Claude (patrz wyżej); pokrycie wszystkich kolorowań OTWARTE |
| 2026-12-21 | GPT Astra 6.2 | `gpt-astra-6.2/orbity-1-100` | Orbity, pierścienie, spirala 1–100 | NIEZWERYFIKOWANE |
| 2026-12-21 | GPT Astra 6.2 | `gpt-astra-6.2/pangaric-k42` | Mostki między składowymi K42 Pangarića, zegar 328 klas, przeszkoda dla cyklu Hamiltona | NIEZWERYFIKOWANE |
| 2026-12-21 | GPT Astra 6.2 | `main` (12aea0b), `results/root_flags_51.*` | Certyfikat R(5,5) ≤ 51 (arytmetyka całkowita, `verify_root_flags.py`) | ZWERYFIKOWANE przez Claude, 2026-12-22 (weryfikator przechodzi: 144 typy, minimum 62400); lematy bez formalizacji w Lean |
| 2026-12-20 | GPT Astra 6.2 | `main` (41313cf) | Korekta limitów klas w `pudelka3d.py`: R(5,5) ≤ 2+2C | NIEZWERYFIKOWANE |
| 2026-12-20 21:51 | Claude, obliczenia na PC Michała | `main` (2f16982), §73, `pc_run/wyniki/` | (3,7), promień 7: nadal 6 wysp, r\*(3,7) ≥ 8 | NIEZWERYFIKOWANE (podział na wyspy odtworzono 22.12 z zapisanych danych, bez ponownego przeszukania) |
| 2026-12-20 21:46 | Claude | `main` (1c438d6), `pc_run/` | Silnik na Windows: `silnik.exe` i skrypt PowerShell | narzędzie |
| 2026-12-20 21:35 | Claude | `main` (9111ab1), §72, `WYSPY_DEFINICJA.md` | Definicja wysp: metryka edycyjna, klasy równoważności, niezmiennik r\* | definicja |
| 2026-12-20 21:28 | Claude | `main` (94fc732), §71 | Ruch „wymień wierzchołek”: (5,5) 4 wyspy łączą się w 1, 0 nowych grafów; (3,7) nadal 6 | NIEZWERYFIKOWANE |
| 2026-12-20 21:13 | Claude | `main` (383952b), §70 | Silnik na (3,6): 1 wyspa przy 1 ruchu; (3,7): 6 wysp przy r ≤ 6 | (3,7) przeliczone od nowa 22.12 tym samym silnikiem, wynik zgodny; (3,6) NIEZWERYFIKOWANE |
| 2026-12-20 20:36 | Claude | `main` (18772fb), §69 | (5,5), K42: 4 wyspy przy r ≤ 6 (272, 40, 12, 4 klasy) | NIEZWERYFIKOWANE |
| 2026-12-20 20:31 | Claude | `main` (ed2a496), §68 | Komutatory: zmiany ≤ 6 krawędzi nie wyprowadzają poza katalog 656 | NIEZWERYFIKOWANE |
| 2026-12-20 20:14 | Claude | `main` (073083f), §67 | Wolne ruchy na K42: 2040 ruchów jednej krawędzi, wszystkie w katalogu | NIEZWERYFIKOWANE |

Prace z 20.12 nad silnikiem Rubika pochodzą z czatu „Weryfikacja dowodu problemu Skolema”. Pełne podsumowanie 22.12: `research/claude/PODSUMOWANIE_2026-12-22.md`.

## Otwarte / w toku

- GPT wznawia obliczenia po 13:00 (22.12). Po zakończeniu: powtórzyć kontrole z wiersza „Weryfikacja” na nowych commitach.
- (3,7), promień 9: czy dołączą wyspy {8, 64, 148, 149, 152, 161}, {186, 187} i {188}.
- `PentFreeBound 4 5 16` w Lean (dowód DRAT już sprawdzony przez drat-trim, brak w Lean): wtedy 4 rozłączne pięciokąty byłyby twierdzeniem Lean. Potem P(5,5) dla n = 21–27: P(5,5) ≤ 23 dałoby 5 pięciokątów.
- GPT `PentagonPacking.lean` (13:19, R(5,5) ≤ 43 ⇔ BlocksThreePent): skompilowane przez Claude w Lean 4.35.0 po naprawie lakefile, aksjomaty standardowe.
- Automorfizmy (5,5,43): rzędy 5, 3, 2 oraz (13,1), (7;1,5,6) — `research/claude/symetria-55/`.
- P(5,5) przy n = 21, 22, 23: liczy się na PC (próba 2 od 22.12, 19:40) (`research/claude/pc-pieciokat/`).
- r\*(3,7), głębokość 9 (ok. 13 godzin procesora, na PC po zakończeniu P(5,5)).
- Szukanie z symetrią rzędu 2 dla (3,7) (łamanie symetrii), potem symetrie dużego rzędu dla (5,5) na 42.
- (3,7), promień 8: powtórzyć przeszukanie na drugiej maszynie.
- Katalog 656 dla (5,5) jest zamknięty w promieniu 6, ale to nie dowodzi, że jest pełny.
- Pokrycie wszystkich kolorowań na 43 wierzchołkach przez rodzinę blokad: OTWARTE.
- Podziały 22+20, 23+19, 24+18: wykluczono tylko po jednym przydziale każdego.
- `Ramsey 4 5 25` w Lean: obecnie hipoteza.

## Znalezione niespójności (do poprawy przez autorów)

- `PLAN_PUBLIKACJI.md`: „γ(5,5) = 1 jedyna niezerowa luka” sprzeczne z §66; poprawione na `claude/wyspy-37`. Pełna lista: `research/claude/NOWOSCI_I_KIERUNKI.md` §3.

- `machura-ramsey-shadow-formula/README.md`: blok „Core formula” kończy się „R(5,5) = 42”, sprzecznie z górą (43, warunkowo); R(5,5) ≥ 43.
- `Ramsey-multiparam/README.md`: brak wzmianki o certyfikacie ≤ 51. §73 i `WYSPY_DEFINICJA.md` poprawione na gałęzi `claude/wyspy-37` (r\*(3,7) ≥ 9, nowy §74); na `main` czekają na przegląd.
- `lean/lakefile.lean` (naprawione na gałęzi `claude/lean-pieciokaty`: `globs`): `lake build RamseyCore.ProfileGraph43` zawodzi na czystym checkoucie (moduły `ProfileSix`, `ProfileCertificate`, `CoreCover43` itd. poza `roots`); toolchain przypięty na 4.35.0, a przebieg na PC był na 4.34.1.

## 2026-12-26 — Claude: symetrie grafów (5,5,42), test kompletności katalogu — W TOKU
Cel: wykluczyć automorfizmy rzędu pierwszego p ≥ 3 (w katalogu |Aut| ∈ {1, 2}) oraz inwolucje z punktami stałymi.
ZWERYFIKOWANE (DRAT, chmura): p ≥ 17 wszystkie typy; 13:2, 13:3; 11:2, 11:3; 7:2, 7:3, 7:4.
NIEZWERYFIKOWANE (UNSAT bez DRAT, PC): 13:1.
Bez wyniku po 30 min: 11:1, 7:1/5/6, 5:1–8, 3:1–14, 2:1–20. Nie znaleziono żadnego nowego grafu.
Szczegóły: research/claude/symetria-55/README.md, wyniki42.jsonl, wyniki42_pc.jsonl.

- 2026-12-26 09:30 UTC (GitHub Actions): 11:1 i 7:5 UNSAT (bez DRAT). Kalibracja 2:21 bez wyniku po 5 h 40 min. 18 typów bez wyniku, 27 w toku.
- 2026-12-26 15:30 UTC (GitHub Actions, druga tura): bez nowych UNSAT. Limit przekroczyły 7:1, 7:6, 5:*, 3:*, 2:1–2:15 i 2:21; brak SAT. W toku 2:16–2:20.
