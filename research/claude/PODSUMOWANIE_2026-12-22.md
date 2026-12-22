# Podsumowanie prac Claude, 22.12.2026

Gałąź `claude/wyspy-37`. Nie zmieniono `main` ani plików GPT. Szczegóły w podkatalogach i w `RESEARCH_LOG.md`.

## 1. Skąd jest praca o silniku Rubika

Praca z 20.12 (§67–§73: wolne ruchy, komutatory, wyspy, ruch „wymień wierzchołek”, definicja wysp, silnik na PC) powstała w czacie Claude „Weryfikacja dowodu problemu Skolema”. Wpisy z tamtej pracy dodano do `RESEARCH_LOG.md`.

## 2. Wyspy (3,7) przy promieniu 8 — `wyspy-37/`

Głębokość 8 policzono na PC 20.12 (895 s), ale wynik nie trafił wtedy do repo. Przy r = 8 sześć wysp łączy się w 4 (182, 6, 2, 1 grafów), więc **r\*(3,7) ≥ 9**. Graf 188 (22 symetrie) nadal jest samotny. Wszystkie 971 sekwencji kończy się w katalogu. Status: jedno pełne przeszukanie, bez powtórzenia.

README §73, nowy §74 i `WYSPY_DEFINICJA.md` poprawiono na tej gałęzi (r\*(3,7) ≥ 9); na `main` czekają na przegląd.

## 3. Ślepy test szukania z symetrią — `symetria-37/`

Szukanie SAT grafów (3,7) z narzuconą symetrią, bez użycia katalogu, odnajduje grafy niedostępne dla silnika: 188 w 0,8 s, a 1, 189 i 190 w 172 s. Wszystkie 18 typów symetrii rzędu 3–11 zgadza się z katalogiem. Rząd 2 jest nierozstrzygnięty. Metoda znajduje tylko grafy z symetrią, a 140 ze 191 grafów (3,7) jej nie ma.

## 4. Progi pięciokąta — `pieciokat-prog/`

P(s,t) to najmniejsze n, przy którym każdy graf bez K_s i bez niezależnego K_t ma indukowany C5 (`PentFreeBound` z `PentagonPacking.lean`, GPT).

| (s,t) | P(s,t) | Granica w Lean | Dowód UNSAT |
|---|---|---|---|
| (3,4) | 8 | 8 | DRAT sprawdzony |
| (3,5) | 10 | 12 | DRAT sprawdzony |
| (4,4) | 12 | 12 | DRAT sprawdzony |
| (4,5) | 16 | 20 | DRAT sprawdzony (780 MiB, 525 s) |
| (5,5) | 21–28 | 32 | dolna: świadek na 20; górna: wniosek niżej |

**Wniosek:** krok `pent_step` z Lean daje P(5,5) ≤ P(4,4) + max(P(4,5), P(5,4)) = 12 + 16 = 28. Każdy kontrprzykład na 43 ma więc **4 rozłączne pięciokąty** (z 43, 38, 33, 28), a zostaje 23 wierzchołki. Do tej pory w Lean były 3 pięciokąty i 28 wierzchołków.

**W Lean (gałąź `claude/lean-pieciokaty`, moduł `PentagonFour.lean`, wieczór 22.12):** z jawnej przesłanki `PentFree45_16` udowodniono `pentFree55_28`, `four_pentagons` i `upper_iff_blocks_four` (R(5,5) ≤ 43 ⇔ BlocksFourPent). Sama przesłanka ma dowód DRAT, ale nie w Lean: jego sprawdzenie w jądrze bez `native_decide` jest za duże (780 MiB).

## 5. Ocena pracy GPT (`gpt-astra-6.2/blokady-k42`)

- Rzetelna i uczciwie opisana. GPT nie twierdzi, że ma dowód R(5,5) = 43.
- `upper_iff_blocks_three` to równoważność: R(5,5) ≤ 43 ⇔ BlocksThreePent. Otwarty krok jest więc tak trudny jak cały problem, a pokrycie pięciokątami jest pełne i bezwarunkowe.
- 328 blokad dotyczy tylko kolorowań z jednym z 328 rdzeni. Pokrycie tą rodziną jest otwarte.
- Moduły z 13:19 skompilowano wieczorem w Lean 4.35.0 na czystym checkoucie, po naprawie lakefile (`globs`); aksjomaty standardowe.

## 6. Błędy Claude poprawione tego dnia

- W `pieciokat-prog/README.md` napisano najpierw, że P(4,5) = 16 nie poprawia granicy dla (5,5). Wzięło się to z błędnie przyjętej reguły rekurencji. Poprawne jest P(5,5) ≤ 28 (pkt 4).
- Skrypt certyfikatu nie wychwytywał wyniku drat-trim, bo przed „s VERIFIED” stoi znak powrotu karetki. Poprawione; wszystkie dowody sprawdzone ponownie.
- Dwa razy do repo trafiły puste pliki z przerwanych przebiegów; usunięte.

## 7. Co jest pewne, a co nie

- **Sprawdzone niezależnie:** świadkowie SAT (zwykły przegląd), kodowanie SAT (`audyt_kodowania.py`: klauzule zakazują dokładnie K_s, niebieskiej K_t i indukowanego C5), dowody UNSAT przez drat-trim (tabela w pkt 4).
- **Przyjęte z literatury:** poprawność łamania symetrii sb_ℓ (Codish, Miller, Prosser, Stuckey, IJCAI 2013). Certyfikat DRAT dotyczy CNF razem z klauzulami łamania symetrii.
- **W Lean warunkowo:** wniosek o 4 pięciokątach (z przesłanki `PentFree45_16`). **Nie w Lean:** same progi pięciokąta.
- **Otwarte:** P(5,5) dla n = 21–27; n = 21, 22, 23 liczą się na PC od 17:18 (`pc-pieciokat/`), r\*(3,7), pokrycie dla R(5,5) ≤ 43.
