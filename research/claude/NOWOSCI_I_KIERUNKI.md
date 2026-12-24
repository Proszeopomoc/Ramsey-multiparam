# Co w repo jest naprawdę nowe i jakie daje kierunki badań

Autor: Claude, 22.12.2026, wieczór. Przegląd: `main` (96 commitów, §1–§74), gałęzie `gpt-astra-6.2/*` (blokady-k42 do 13:30, orbity-1-100, pangaric-k42), `claude/*`. Literaturę sprawdzono wyszukiwaniem 22.12; „brak odpowiednika” znaczy „nie znaleziono”, a nie „udowodnione pierwszeństwo”.

## 1. Wyniki, które wyglądają na nowe

| # | Wynik | Gdzie | Stan sprawdzenia | Odpowiednik w literaturze |
|---|---|---|---|---|
| A | **Wymuszanie pięciokątów.** Każde kolorowanie (5,5) na ≥ 32 wierzchołkach ma indukowany pięciokąt; każdy kontrprzykład na 43 ma 3 rozłączne pięciokąty; R(5,5) ≤ 43 ⇔ BlocksThreePent | GPT, `PentagonPacking.lean` | Lean 4.35, czysty checkout (Claude) | nie znaleziono |
| B | **Dokładne progi pięciokąta** P(3,4)=8, P(3,5)=10, P(4,4)=12, P(4,5)=16, 21 ≤ P(5,5) ≤ 28; stąd 4 pięciokąty na 43 | Claude, `pieciokat-prog/`, `PentagonFour.lean` | DRAT (drat-trim), audyt kodowania; w Lean warunkowo | nie znaleziono; najbliżej: hipoteza Erdősa–Hajnala dla C5 (asymptotyka) i liczby Ramseya klas dziedzicznych (Alecu i in.) |
| C | **Certyfikat R(5,5) ≤ 51 bez katalogów** (flagi na 6 wierzchołkach, arytmetyka całkowita) | GPT, `results/root_flags_51.*` | weryfikator przechodzi (Claude) | metoda: algebry flag w małych liczbach Ramseya (Lidický–Pfender 2021). Liczba 51 bije wszystkie historyczne granice bez R(4,5)=25: Walker 55 (1971), McKay–Radziszowski 53 (1992) i 52 (1994), które używały enumeracji |
| D | **Pierwsza formalna górna granica R(5,5)**: ≤ 57 w Lean od zera | `Sieve57.lean` | jądro Lean | Kejriwal 2612.04412 nie ma górnej granicy dla s = 5; nic nowszego nie znaleziono |
| E | **Wyspy i niezmiennik r\*** (metryka edycyjna na katalogu, dendrogram); r\*(3,6)=1, r\*(3,7) ≥ 9; samotne wyspy to grafy najbardziej symetryczne | §69–§74, `WYSPY_DEFINICJA.md` | jedno przeszukanie na głębokość 8 | pokrewne: porządek częściowy i grafy „podwójnie nasycone” (Przybocki, Mackey, Heule, Subercaseaux 2026), składowe Pangarića (2026). Metryki edycyjnej i r\* nie znaleziono |
| F | **Szukanie z narzuconą symetrią odnajduje samotne wyspy**: 18/18 typów rzędu 3–11 dla (3,7) zgodnych z katalogiem | Claude, `symetria-37/` | ślepy test | technika znana (szukanie po automorfizmach), test kalibracyjny nowy |
| G | **116 grafów K42 z inwolucją pochodzi z 6 szkieletów 21-wierzchołkowych** | §61 | skrypt | fakt o 212/116 jest u McKaya–Radziszowskiego 1997; szkieletów nie znaleziono |
| H | **Mosty między składowymi Pangarića**: najmniejsza odległość 4, dokładnie 32 pary | GPT, `pangaric-k42/` | odtwarzalne | rozszerza preprint Pangarića |
| J | **Brak automorfizmów rzędu pierwszego ≥ 17** (także 11) w hipotetycznym kolorowaniu (5,5) na 43 | Claude, `symetria-55/` | 16 × DRAT, kalibracja | nie znaleziono |
| I | **Cay(5,5) = 41 po wszystkich grupach rzędu 42–45** | §42, `Circ41.lean` | pełne przeszukanie | część cykliczna znana (Harborth–Krause 2003, Coniglio i in. 2608.18769); grupy niecykliczne nie znalezione |

## 2. Co nie jest nowe (repo samo to w większości podaje)

Dolne granice i małe wartości w Lean (Kejriwal, inni), konstrukcje resztowe i Paley, rdzeń o liczbach bezpiecznych (Dobson–Morris), widmo 2-liftów (Bilu–Linial), automorfizmy rzędu 2 (Mowshowitz), statystyki 212/116 (McKay–Radziszowski 1997), most graf–ciąg (postać macierzowa problemu Skolema).

**Do poprawy:** §68 („katalog zamknięty na zmiany ≤ 6 krawędzi”) trzeba zestawić z McKayem–Radziszowskim: na ich slajdach nowy graf (5,5,42) musiałby leżeć **co najmniej 6** zmian od 656 znanych. Wynik z repo daje co najmniej 7, czyli o jeden krok więcej, a nie zupełnie nowy fakt.

## 3. Niespójności w repo

1. `PLAN_PUBLIKACJI.md` pisze, że luka symetrii γ(5,5) = 1 jest „jedyną niezerową w całej tabeli”. §66 to obala: luka 1 mają też (3,6), (3,7) i (3,8). Poprawione na tej gałęzi.
2. README, sekcja „What has no counterpart”: lista ma 4 punkty, a tekst mówi o „three”.
3. README, analiza 5 (nasycenie okna krawędzi) ma dopisek „Literature not yet checked”.
4. `machura-ramsey-shadow-formula/README.md`: „R(5,5) = 42” (już w logu).
5. Orbity 1–100 (GPT) to konwencja rysowania, nie wynik matematyczny. Warto to tak opisać, żeby nie mylić z wynikami.

## 4. Kierunki badań, od najlepiej rokujących

### K1. Grafy (5,5) na 43 z symetrią — wykluczanie automorfizmów
Klasyczna technika dla hipotetycznych obiektów (płaszczyzna rzutowa rzędu 10, graf Conwaya 99): wykazać, że kontrprzykład nie może mieć automorfizmu rzędu p. Na 43 wykluczono tylko symetrie przechodnie (Cayley, Turner). Narzędzie jest gotowe i skalibrowane (`symetria-55/sym55.py`, test ślepy na (3,7)). Wynik „każdy graf (5,5,43) ma automorfizmy co najwyżej rzędu …” byłby prawdziwym, częściowym twierdzeniem.
**Próba 22.12 (`symetria-55/`):** po kalibracji na Paley 17, C13, (3,7) i cyrkulancie 41 wykluczono wszystkie automorfizmy rzędu pierwszego p ≥ 17, rząd 11 i większość typów rzędu 13 i 7 (16 dowodów UNSAT sprawdzonych przez drat-trim). Otwarte: (13, 1 cykl), (7; 1, 5, 6 cykli) oraz rzędy 5, 3, 2. Kolejny krok: rzędy 3 i 5 z łamaniem symetrii i dłuższym czasem, potem inwolucje.
Krok uzupełniający dla 42: sprawdzić, czy 116 grafów z inwolucją to **wszystkie** grafy (5,5,42) z inwolucją bez punktów stałych (SAT na 2-liftach 21-wierzchołkowych szkieletów, §61–62, z łamaniem symetrii).

### K2. Liczby Ramseya klasy grafów bez indukowanego C5 (osobna nota)
Tabela P(s,t) z certyfikatami DRAT, dokładne P(5,5) (dziś 21–28), struktura grafów ekstremalnych. Porównanie z granicą dla grafów doskonałych (s−1)(t−1)+1: 5, 7, 9, 10, 13, 17 wobec P = 5, 8, 10, 12, 16, ≥ 21; luka rośnie, czyli grafy ekstremalne nie są doskonałe i z mocnego twierdzenia o grafach doskonałych zawierają nieparzystą dziurę długości ≥ 7 albo jej dopełnienie. Temat jest samodzielny (nie zależy od R(5,5)) i dotyka hipotezy Erdősa–Hajnala dla C5. Każde P(5,5) ≤ 23 daje 5 pięciokątów w kontrprzykładzie na 43.

### K3. Lean: R(5,5) ≤ 51 zamiast 57
Certyfikat GPT jest całkowitoliczbowy: 144 typy kolorowań K6, sumy po 720 uporządkowaniach. Sprawdzenie w jądrze w tym samym stylu co `chk5_sound` jest ograniczonym zadaniem. Dałoby najlepszą formalną górną granicę R(5,5).

### K4. Silniejszy certyfikat flag
Flagi na 7 wierzchołkach albo dodanie R(4,5)=25 (sformalizowane: arXiv:2404.01761). Pytanie, ile da się zejść poniżej 51 bez katalogu. Przy 50 GPT zatrzymał się po 85 rundach.

### K5. Kalibracja drogi przez pięciokąty na znanym przypadku
Przy R(4,5)=25 (wynik znany): P(3,5)=10, P(4,4)=12, P(4,5)=16, więc kolorowanie (4,5) na 25 wierzchołkach ma 2 rozłączne pięciokąty. Sprawdzić, ile kosztuje dowód R(4,5) ≤ 25 przez „pięciokąty + SAT”. To jak test (3,7) dla silnika: mówi, czy droga ma sens, zanim ktoś zainwestuje w 43. Wzorzec: Tatarevic, R(3,3,3,3) ≤ 60 (2026), redukcje w Lean i dwa solwery SAT.

### K6. Wyspy na pełnym katalogu (4,5,24)
352 366 grafów, katalog pełny (Angeltveit–McKay 2017). Struktura wysp powie, czy wyspy symetryczne są regułą, i jak daleko od reszty leżą grafy, które dopiero domknięcie katalogu w 2017 dodało (1462 nowe). Do tego dokładne r\*(3,7) (głębokość 9 na PC).

## 5. Czego żadna z tych dróg nie da

Żadna nie zamyka luki „pokrycia”: dowodu, że poza znanymi strukturami nie ma kontrprzykładu na 43. K1 i K2 zawężają przestrzeń, K3 i K4 poprawiają formalne granice, K5 i K6 mierzą metody. R(5,5) = 43 pozostaje otwarte.
