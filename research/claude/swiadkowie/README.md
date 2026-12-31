# Świadkowie twardości — laboratorium na pełnych katalogach (31.12.2026)

Cel (M. Machura): uniwersalne prawo wiążące twardość, luz, pojemność i przecięcia świadków, które wykluczy |B| = 17
(wierzchołek stopnia 24 w dobrym K42) i przeniesie się na kolejne stopnie. Udowodnione w Lean: `Swiadek.lean`, `Stopien21.lean`.

## Pomiar 1 — okno stopni (`stopnie_okno.py`, `wyniki_okno.txt`)
W pełnych katalogach (3,7,22), (3,8,27), (4,5,24) występuje **każdy** stopień dozwolony przez R, w tym maksymalny
(6, 7 i 13). W znanym katalogu (5,5,42) (656 grafów; pełność nieudowodniona) stopnie 19–22 z okna 17–24.

## Pomiar 2 — odpowiednik stopnia 24 w (4,5,24) (`swiadkowie45.py`, `wyniki_swiadkowie45.txt`)
Wierzchołek stopnia 13 w (4,5,24): A = pełne czerwone sąsiedztwo (3,5,13), wszystkie niebieskie krawędzie przy v twarde,
B = 10 wierzchołków. Świadek = czerwona krawędź A, z którą x jest czerwono połączony; pojemność P(e) ≤ 3 (ten sam dowód co w `Swiadek`).
* 961 grafów, 1034 takie wierzchołki; każdy x ma ≥ 4 świadków;
* pojemność wysycona: P(e) = 3 dla 18988 z 26884 czerwonych krawędzi A;
* para ze wspólnym świadkiem: zawsze niebieska (27927, zgodnie z twierdzeniem); bez wspólnego: czerwona 17175, niebieska 1428.

Wniosek (dowód, nie hipoteza): układ „pełne sąsiedztwo + twardość + świadkowie + pojemność ≤ 3 + sprzeczność par” **istnieje** piętro niżej.
Prawo, które wyklucza |B| = 17 w (5,5,42), musi więc zawierać coś, co odróżnia oba piętra; każde kandydujące prawo
sprawdzamy najpierw tutaj — jeśli „wyklucza” ten istniejący układ, jest fałszywe.

## Pomiar 3 — przestrzeń profili S ⊆ A (`profile.c`, workflow `profile_lab`, przebieg 52979011464, `wyniki_profile.txt`)
Profil x ∈ B = czerwoni sąsiedzi x w A. Dopuszczalny: S zawiera świadka, A∖S bez niebieskiej K_{t−1} (twierdzenia z Lean).
Para profili może mieć krawędź czerwoną tylko, gdy S∩T nie zawiera czerwonej K_{s−2}; niebieską tylko, gdy A∖(S∪T) nie zawiera niebieskiej K_{t−2}.

| piętro | A | dopuszczalnych profili | |S| | pary z dozwoloną krawędzią CZERWONĄ | potrzebne czerwone krawędzie przy każdym x (Lean) |
|---|---|---|---|---|---|
| (4,5), stopień 13 | (3,5,13), 13 wierzch. | 3459 / 8192 | 5–13 | 5,9% | ≥ 1 (R(3,4) = 9) |
| (5,5), stopień 24 | 8 grafów R(4,5,24) | 1,38–1,58 mln / 16,8 mln | 7–24 | 1,3–1,5% | ≥ 3 (`niebiescy_w_B`, R(3,5) = 14) |

Pomiar (nie dowód): na piętrze (5,5) czerwona krawędź w B jest dozwolona w ok. 4 razy mniejszej części par profili,
a każdy x potrzebuje co najmniej 3 czerwonych sąsiadów w B (piętro niżej: 1), a do tego B musi zawierać czerwoną K4 (`Czworka`).
To kandydat na składnik odróżniający piętra; następny krok — czy 17 profili z takimi czerwonymi zgodnościami w ogóle się mieści.

## Pomiar 4 — kontrola pomiaru 3 na prawdziwych grafach (przebieg 52990757278)
| przypadek | istnieje? | czerwone dozwolone w losowych parach profili | wymagane czerwone przy x (Lean) | rzeczywiście: min / średnio | udział czerwonych par w prawdziwym B |
|---|---|---|---|---|---|
| (4,5), stopień 13 (1034 wierzch.) | tak | 5,9% | ≥ 1 (`pietro45`) | min 2 | 36,9% |
| (5,5,42), stopień 22 (graf 1, v = 39) | tak | 4,6% | ≥ 5 (`pietro55`, |B| = 19) | min 6, średnio 8,95 | 49,7% |
| (5,5), stopień 24 (8 grafów A) | ? | 1,3–1,5% | ≥ 3 (`pietro55`, |B| = 17) | — | — |

Sprawdzenie zgodności: wszystkie prawdziwe profile są dopuszczalne i wszystkie prawdziwe pary spełniają warunki zgodności (100%).
Wniosek (poprawka do pomiaru 3): **gęstość zgodności w losowych parach nie jest prawem.** Prawdziwe kolorowania wybierają profile bardzo
nielosowo: przy stopniu 22 losowo dozwolone jest 4,6% czerwonych par, a w prawdziwym B czerwonych jest 49,7% par, przy wymaganych ≥ 5 czerwonych —
i ten przypadek istnieje. Sam stosunek „rzadziej dozwolone, więcej potrzebne” niczego nie wyklucza. Udowodnione zostaje prawo
`niebiescy_w_B_ogolnie` (wymagana liczba czerwonych przy x); pytanie otwarte to łączna zgodność 17 profili, nie gęstość par.

## Pomiar 5 — prawo pokrycia po stronie B (Lean: `Pokrycie.pokrycie_B`; `pokrycie_B_lab.py`, przebieg 53005771198)
(B ∖ H) ∪ Z, H trafia wszystkie czerwone K_{s−1} w B, Z ⊆ A czyste ⇒ |B| − |H| + |Z| ≤ R(s−1, t−1) − 1. Maksimum liczone przy H rozmiaru τ i τ+1.
| przypadek | |B| | τ (czerwone K_{s−1} w B) | max |B| − |H| + |Z| | granica | luz |
|---|---|---|---|---|---|
| (4,5), stopień 13 (1034 wierzch.) | 10 | 2 (425), 3 (609) | 8 we wszystkich 1034 | 8 (R(3,4) − 1) | 0 |
| (5,5,42), stopień 22 (graf 1, v = 39) | 19 | 6 | 14 (|H| = 6, |Z| = 1) | 17 (R(4,4) − 1) | 3 |
Pomiar: piętro niżej prawo jest zawsze osiągane z równością; w znanym (5,5,42) przy stopniu 22 zostaje luz 3 (czerwonych K4 w B jest dużo, τ = 6).
Przy stopniu 24 (|B| = 17) prawo wymaga |Z| ≤ |H|. Następny pomiar: wszystkie wierzchołki stopnia 22 w 328 grafach (5,5,42).

## Pomiar 6 — pokrycie po stronie B na całym katalogu (workflow `pokrycie_B`, przebieg 53011367663, `wyniki_pokrycie_B.txt`)
Wszystkie 3780 wierzchołków stopnia 22 w 328 grafach (5,5,42) w obu kolorach (= wszystkie 656 grafów). |B| = 19, granica R(4,4) − 1 = 17.
* τ (czerwone K4 w B): 6 dla 3644, 5 dla 136;
* max |B| − |H| + |Z| (przy |H| ∈ {τ, τ+1}): 14 dla 3524, 13 dla 250, 15 dla 6; **żaden wierzchołek nie dochodzi do 17**;
* luz: 3 (3524), 4 (250), 2 (6).
Piętro niżej (stopień 13 w (4,5,24)): luz 0 we wszystkich 1034. Pomiar: w (5,5,42) prawo z R(4,4) ma zawsze luz co najmniej 2,
piętro niżej prawo z R(3,4) jest zawsze ciasne. Zastrzeżenie: maksimum liczone tylko dla |H| ∈ {τ, τ+1}.

## Pomiar 7 — skąd zapas: β(B), największy podzbiór niebieskiego sąsiedztwa bez czerwonej K4 (workflow `beta_B`, przebieg 53024956243)
Wszystkie 27 552 wierzchołki 656 grafów (5,5,42) (328 × 2 kolory × 42). B nie ma niebieskiej K4, więc podzbiór bez czerwonej K4 jest grafem (4,4):
granica R(4,4) − 1 = 17.
| |B| | stopień | wierzchołków | β(B) | średnio czerwonych K4 w B |
|---|---|---|---|---|
| 19 | 22 | 3780 | 13: 3644, 14: 136 | 47,7 |
| 20 | 21 | 9996 | 13: 8368, 14: 1628 | 67,9 |
| 21 | 20 | 9996 | 13: 6660, 14: 3336 | 106,7 |
| 22 | 19 | 3780 | 13: 2000, 14: 1780 | 142,1 |
**β(B) ∈ {13, 14} dla każdego wierzchołka każdego znanego grafu, niezależnie od |B| (19–22); nigdy 15, 16 ani 17.**
Piętro niżej (stopień 13 w (4,5,24), granica R(3,4) − 1 = 8): β = 8 w 425 z 1034 (granica osiągana), 7 w pozostałych.
Zapas prawa pokrycia po stronie B (pomiar 6) pochodzi więc prawie w całości z B: 17 − 14 = 3.
Hipoteza C1 (do sprawdzenia, nie prawo): w dobrym K42 niebieskie sąsiedztwo żadnego wierzchołka nie zawiera grafu (4,4) na 15 lub więcej
wierzchołkach (katalog McKaya: R(4,4,15) — 640 grafów, R(4,4,16) — 2, R(4,4,17) — 1; poprawka: wcześniej błędnie „kilka” na 15).
