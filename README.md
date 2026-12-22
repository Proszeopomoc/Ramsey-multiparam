# ramsey-multiparam

Exploratory study of critical Ramsey graphs across families R(3,3) … R(5,5):
many graph parameters at once, compared with degree-matched random graphs,
plus Lean 4 checks of the exact statements that follow from them.

Author: Michał Machura. Work done with AI models (ChatGPT, Claude); every
exact claim below is checked by the Lean 4 kernel or by a reproducible script.

**Status: research notes, not a proof of any new Ramsey bound.**

## What here is new, and what is not (checked 20 Dec 2026)

Read this first. It is deliberately at the top so no reader has to hunt for it.
Details and search notes: `results/pierwszenstwo.txt`.

**Already done by others — this repo is NOT first:**

| Result | Where it already exists |
|---|---|
| R(5,5) ≥ 43 in Lean, from Exoo's 42-vertex graph | Kejriwal, *Small Ramsey numbers in Lean*, arXiv:2612.04412 (5 Dec 2026); github.com/ajprjx/ramsey-55; Singh (2026), arXiv:2612.16697 |
| R(5,5) ≥ 42 in Lean, from the circulant C41 | github.com/BigO-Hunter/ramsey-5-5-lean-certificate |
| R(3,3)=6, R(3,4)=9, R(3,5)=14, R(4,4)=18, R(3,6)=18 in Lean | Kejriwal, arXiv:2612.04412 |
| R(4,5) ≤ 31 and R(3,7)…R(3,10) upper bounds in Lean | Kejriwal, arXiv:2612.04412 |
| R(4,5) = 25 formally | arXiv:2404.01761 |
| The conjecture R(5,5) = 43 | standard since Exoo 1989 / McKay–Radziszowski |
| The arithmetic of safe primes and circulant automorphisms | Dobson & Morris, arXiv:1203.0707 |
| Circulant colourings as the source of small-Ramsey lower bounds | Kalbfleisch 1966; Calkin–Erdős–Tovey; Lindsay–Cain |

So `Witnesses.lean`, `Exoo42.lean`, `R55Lower.lean` and `Exact.lean` reproduce
work that already exists. They were written independently here, but they are not
new results.

**What has no counterpart found so far:**

1. **An unconditional upper bound for R(5,5) proved in Lean from scratch** —
   `RamseyCore/Sieve.lean` (R(5,5) ≤ 58) and `RamseyCore/Sieve57.lean`
   (R(5,5) ≤ 57), built from R(3,5) = 14 plus pure counting (Goodman, the funnel,
   a rigidity lemma and integrality). Kejriwal's paper gives **no** upper bound
   for R(5,5); its largest s for upper bounds is 4.
2. The exhaustive circulant sweep for (5,5) at n = 37…45 as one table
   (§30 below): best is n = 41, and nothing at 42, 43, 44, 45.
3. The bridge from safe primes to which orders can carry residue constructions,
   d((p−1)/2), and that every record-carrying prime is a non-safe prime (§26–29).
4. **The exact value `Cay(5,5) = 41`** and the symmetry gap it defines (§42).

These three are stated as *not found*, not as *proved first*. Anyone citing this
repo should re-check the literature; the searches behind the table above are
recorded in `results/pierwszenstwo.txt`.

## Lean 4 (core only: no Mathlib, no native_decide)

| File | Statement | Axioms |
|---|---|---|
| `RamseyCore/Walks.lean` | General: if walk vectors satisfy a 3-term recurrence at the start, they satisfy it forever. Instance: walks in the Paley graph P17 satisfy w(k+3) = 7w(k+2) + 12w(k+1) − 32w(k). | propext, Quot.sound |
| `RamseyCore/Witnesses.lean` | Lower bounds R(3,3) > 5, R(3,4) > 8, R(3,5) > 13, R(4,4) > 17 by explicit circulant colourings; Goodman's triangle identity checked on these graphs. | propext, Quot.sound |
| `RamseyCore/Recursion.lean` | **The funnel, for every colouring.** Erdős–Szekeres step R(s+1,t+1) ≤ R(s,t+1) + R(s+1,t); colour swap; R(3,3) ≤ 6, R(3,4) ≤ 10, R(3,5) ≤ 15. Windows: red/blue degree < R(s,t+1) / R(s+1,t); a red edge has fewer than R(s−1,t+1) common red neighbours. For (5,5): every red edge has ≤ 14 common red neighbours (unconditional); red degree ≤ 24 and R(5,5) ≤ 50 *conditional on* R(4,5) ≤ 25 (a computer proof by McKay–Radziszowski, not formalised here). | propext, Quot.sound |
| `RamseyCore/Parity.lean` | Handshake lemma (sum of red degrees is even) and the parity step: if a, b are even then R(s+1,t+1) ≤ a + b − 1. Gives R(3,4) ≤ 9, R(3,5) ≤ 14, and for (5,5): **every red edge has at most 13 common red neighbours** — the value reached by all known R(5,5) graphs. | propext, Classical.choice, Quot.sound |
| `RamseyCore/Exact.lean` | **R(3,3) = 6, R(3,4) = 9, R(3,5) = 14, R(4,4) = 18**, each as `Ramsey s t m ∧ ¬ Ramsey s t (m−1)`: upper bound from the recursion, lower bound from a kernel-checked circulant colouring. | propext, Classical.choice, Quot.sound |
| `RamseyCore/R55Lower.lean` | **¬ Ramsey 5 5 42**, i.e. R(5,5) > 42, in the same form as the exact values (Exoo's colouring). | propext, Classical.choice, Quot.sound |
| `RamseyCore/Goodman.lean` | **Goodman's identity for every colouring of K_n** (ordered form): #non-monochromatic ordered triples = 3 · Σ_a r_a b_a. Proof by double counting "mixed angles" and permutation invariance of triple sums. Checks: C5 gives 60 = 60, P17 gives 3264 = 3264. | propext, Quot.sound |
| `RamseyCore/Sieve.lean` | **First inequality sieve: R(5,5) ≤ 58, from scratch.** Goodman + edge window (every red/blue edge in ≤ 13 monochromatic triangles, from R(3,5)=14) + 4·r·b ≤ (n−1)² give n(n−2) ≤ ¾·n(n−1) + 13n, impossible for n = 58. General inequality `sieve_ineq` holds for every n. Weaker than the known bound 46, but the whole chain is kernel-checked without assumptions. | propext, Classical.choice, Quot.sound |
| `RamseyCore/Sieve57.lean` | **Second rung: R(5,5) ≤ 57, from scratch.** Now with the GENERAL rigidity lemma `rigid_45_gen`: a (4,5)-colouring on d vertices with d even and 3 ∤ d has at most 13d/2 − 1 red edges. Special case `rigid_45_28`: a colouring of 28 vertices with no red K4 and no blue K5 has at most 181 red edges (182 would force all red degrees 13, every red neighbourhood 4-regular, hence 28·26/3 triangles — not an integer). This breaks the exact tightness of the first sieve at n = 57. | propext, Classical.choice, Quot.sound |
| `RamseyCore/SafePrime.lean` | **Safe primes and square circulant colourings.** General theorem `divisors_two_mul_prime`: for a prime q > 2 the divisors of 2q are exactly 1, 2, q, 2q — the arithmetic reason a multiplier group containing −1 has order 2 or everything. Combinatorial consequence kernel-checked for concrete p: `onlyTrivial_5/7/11` (safe primes: every symmetric nontrivial difference set has only the multipliers 1 and p−1) and `rich_13/17` (not safe primes: a richer one exists). | propext, Quot.sound |
| `RamseyCore/Circ41.lean` | **The largest Cayley (5,5)-colouring**: the circulant on 41 points with red distances {2,3,4,6,7,9,10,11,15,16}, 20-regular in both colours, no monochromatic K5 in either. The witness half of `Cay(5,5) = 41`. | propext, Quot.sound |
| `RamseyCore/Exoo42.lean` | R(5,5) > 42: Exoo's colouring of K42 has no red K5 and no blue K5. | propext, Quot.sound |

Clique checkers are Boolean functions with a soundness theorem proved once
(`chk3_sound`, `chk4_sound`, `chk5_sound`, `chk5p_sound`); the kernel then only
evaluates the checker. Negative control: adding a red K5 to Exoo's graph makes
the check fail. Build: `cd lean && lake build`.

## Analyses (`analysis/`, results in `results/`)

1. **Equal-spacing sphere embeddings** (`dokladnie.py`, `wszystkie.py`): exact
   minimal dimension for two-distance embeddings. All 656 known R(5,5) graphs need
   40 of 41 dimensions — but so do random graphs. *Negative result:* this measure
   reflects symmetry, not the Ramsey property.
2. **Packing in a bounded "glass"** (`szklanka*.py`, `kontrola.py`, `potwierdzenie.py`):
   no robust difference from degree-matched random graphs (≤ 2 %). *Negative result.*
3. **Multi-parameter comparison** (`cechy_rodziny.py`): across families, critical
   graphs distribute triangles over edges and neighbourhood densities more evenly
   than random graphs; symmetry and spectral signatures appear in small families
   and weaken sharply at R(5,5).
4. **Full negative spectrum** (`ujemne.py`): distance from random graphs is 10–56×
   the random-vs-random baseline for R(3,4) … R(4,6), only 5–6× for R(5,5).

5. **Edge window is saturated** (`okno_krawedzi.py`): in all 328 known R(5,5) graphs
   (and complements) some edge has exactly 13 = R(3,5) − 1 common neighbours, the
   maximum allowed; all 6,072 such neighbourhoods are the unique (3,5,13)-graph,
   the circulant C13(1,5) of cubic residues mod 13. The second half is forced by the
   uniqueness of that graph; the observation is that every known graph saturates the window.

Items 3–5 are observations on known graphs (R(4,6) and R(5,5) sets are
incomplete), not theorems. Literature not yet checked.

## Plan

1. ~~Windows, parity, exact small values~~ done (`Recursion`, `Parity`, `Exact`).
   ~~R(5,5) > 42 as `¬ Ramsey 5 5 42`~~ done (`R55Lower`).
2. ~~Goodman's identity as a general theorem~~ done (`Goodman`).
3. Linear-inequality certificates (counting identities + windows), checked by the
   kernel. First rung done: R(5,5) ≤ 58 (`Sieve`). Next: refine by edge-type
   counts (how many edges have k common neighbours, k ≤ 13) and K4 counts,
   aiming to reproduce the known R(5,5) ≤ 49.
   Numerical exploration (`analysis/sito_rekurencyjne.py`, not yet in Lean): a
   recursive edge-count sieve (Goodman + neighbourhood edge bounds +
   integrality, classical Graver–Yackel style) gives R(4,5) ≤ 30, R(4,6) ≤ 46,
   R(5,5) ≤ 57. Pure counting only; no graph catalogues. The R(5,5) ≤ 57 step
   is now kernel-checked (`Sieve57`).
   K4 level (`analysis/k4_45.py`, `r55_from45.py`, numerical, not yet Lean): edge
   types (common red / blue neighbours) + two exact second-moment identities
   linking K4 counts to edge data (verified on random colourings,
   `check_identities.py`; every constraint checked on 200 real (4,5,24) graphs,
   `validate45.py`) give **R(4,5) ≤ 29** and, propagated, **R(5,5) ≤ 54**.
   Third order (`k4_55.py`, `k4_55b.py`, `table45.py`): edge types and K4
   identities at the (5,5) level itself, with joint edge/triangle tables of the
   (4,5) neighbourhoods. **Negative result: no gain below 54.** Aggregated counts
   (degrees, common neighbours, triangles, K4) appear saturated; the solver
   reaches feasibility by mixing extreme vertex types, which only "who is next
   to whom" constraints could forbid.
6. **Rings around a centre** (`pierscienie.py`, `pierscienie2.py`, `prawo12.py`):
   orbit rings exist only in the small symmetric graphs (C5, C8, C13, Paley17);
   299/300 sampled (4,5,24) and 300/300 sampled (5,5,42) graphs have trivial vertex
   stabilisers. Metric rings (by number of common neighbours with the centre) show
   structure: in (5,5,42) the red rings are dense in the middle (x = 9–10, density
   ≈ 0.45) and sparse at the extremes (x = 12, 13: average density 0.00); blue
   rings get sparser as y grows. No every-second/every-third alternation. The
   candidate law "rings x ≥ 12 are red-independent" held in a 60-graph sample but
   **fails** on the full set (169 of 27 289 pairs) — not a law.
   A provable adjacency law (monochromatic triangle v,u1,u2: x1 + x2 − z ≤ deg v;
   `check_adj.py`) was added to the sieves: no gain.
7. **Perimeters from a centre** (`obwody.py`, `obwody2.py`, degree-matched random
   controls). Step layers: in the samples every critical graph had exactly 2
   layers from any centre (random degree-matched C13 often needs 3). Full check
   (`c/links.c`, `results/links_min.txt`): **not universal** — 71 of 352 366
   (4,5,24) graphs have a blue pair with no common red neighbour (3 red layers). In (4,5,24)
   the inner red layer is a closed perimeter (Hamiltonian cycle) in 114/120 cases
   vs 74/120 for random. Minimum inward links over all graphs: (4,5,24) 0–4 (not
   a law); (5,5,42) ≥ 6 in both colours in all 328 graphs. Used as a hypothesis
   ("every pair has ≥ 6 common neighbours in the other colour") in the third-order
   sieve it changes nothing: for n ≥ 43 the degrees already force such counts.
   Rigid-distance spheres (red = 1, blue = b, exact two-distance embedding,
   nested): every proper shell is in general position (dimension = points − 1)
   in real and random graphs alike; only the whole set of the symmetric graphs is
   compressed (C13 0.67, Paley17 0.50). Nesting depth stops exactly at the
   forbidden clique (the funnel), so it adds no new constraint. Negative.
8. **Rings and figures, both colours together** (`okregi*.py`, `figury.py`;
   rigid distances red = 1, blue = b, top directions of the exact embedding).
   (5,5,42) graphs lie on a **thin 4D shell**: thickness 0.09 vs 0.23 for random;
   326 of all 328 are thinner than the thinnest of 328 random controls
   (`results/okregi_4d.png`). Not present in (4,5,24) or the other families.
   Other figures (torus, cube corners, regular polygon, polytope clusters) show
   nothing beyond the small symmetric graphs, except one effect common to **all**
   critical families: they are **less clumpy** than random graphs (best cluster
   silhouette lower in every family: e.g. (3,7,22) 0.25 vs 0.32, (4,6,35) 0.22 vs
   0.27, (5,5,42) 0.22 vs 0.25) — points spread more evenly.
9. **Evenness as numbers** (`rownosc.py`, `even_test.py`). Measures vs random:
   second eigenvalue λ2/d and the spread of common-neighbour counts. Complete
   separation from random in (3,6,17), (3,7,22) (λ2/d 0.38–0.40 vs 0.58; blue-pair
   codegree spread 0.43 vs 0.64), (4,5,24) and (4,6,35) (red-pair codegree spread
   0.14–0.18 vs 0.29–0.33). Weak in (5,5,42) (0.154 vs 0.185). As a hypothesis in
   the third-order sieve ("spread of common neighbours ≤ 0.18 in both colours",
   the maximum over all 328 real graphs) it narrows the average codegree at n = 53
   to 11.75–12.25 but **does not exclude** n = 51–53.
10. **Hypothetical experiment for R(6,t)** (`hipoteza6.py`, `hipoteza6b.py`):
   assume every unknown R(s,t) equals its best known lower bound (survey rev. 18,
   2026) and run the pure sieve. The hypothetical table is self-consistent for
   t = 1..9. Room left by counting above each assumed value (other values kept
   hypothetical): R(6,4) ≤ 43, R(6,5) ≤ 79, R(6,6) ≤ 118, R(6,7) ≤ 181,
   R(6,8) ≤ 216, R(6,9) ≤ 267 (conditional statements, not theorems).
   Ratio assumed/ceiling: 0.84, 0.75, 0.86, 0.64, 0.62, 0.69 — the lower bounds
   for R(6,7) and R(6,8) sit unusually far below what counting allows.
11. **Primes and rays** (`c/reszty.c`, `results/reszty.txt`). The "rays from the
   centre" visible in circular drawings of Ramsey graphs are residue classes: a
   circulant/Cayley graph on Z_p joins i,j when i−j lies in a union of cosets of
   a multiplicative subgroup mod p — the same classes that make the arms of a
   prime plate. Scanning primes p ≤ 113 and subgroup indices 2..6 reproduces
   **R(3,5) > 13, R(4,4) > 17 and R(6,6) > 101 exactly at the official record**
   (Paley graphs), but only R(5,5) > 37, short of Exoo's 42. So the (5,5) family
   is precisely where the prime-ray constructions stop being optimal — consistent
   with §6 (no critical (5,5,42) graph has any symmetry at all).
   **Prior art:** this is classical, not new. Paley/cyclic colourings are the
   standard source of these bounds; R(6,6) ≥ 102 from the Paley colouring of K101
   is due to Kalbfleisch (1966), and the same colouring was used by Exoo and
   Tatarevic (arXiv:1504.02403) to improve R(6,7) and R(6,8). Our scan is an
   independent reproduction.

## 57. Graf rodzi ciąg: dokładne porównanie na małych liczbach

`analysis/ciagi_z_grafow.py`, `results/ciagi_z_grafow.txt`, Lean: `RamseyCore/WalkSeq.lean`.
Dla każdego grafu krytycznego ciąg w_k = tr(A^k) spełnia rekurencję liniową rzędu = liczba różnych wartości własnych.
Rzędy: C5 → 3, Paley17 → 3, C13(1,5) → 4, (3,4)/8 → 5–7, (3,6)/17 → 12–17, cyrkulant 41 → 21, **Exoo 42 → 42 (wielomian charakterystyczny nierozkładalny)**.
Grafy samodopełniające (C5, Paley17, cyrkulant 41) mają identyczny ciąg czerwony i niebieski.
Warunek „bez trójkąta” to dokładnie zero ciągu w_3 = 0; dla K4, K5 takie zero nie istnieje — stąd przepaść między s=3 a s≥4.
Lean sprawdza wyrazy i rekurencje dla C5 i Paley17 na skończenie wielu k (nie dla wszystkich k).

## 58. Sklejanie grafów = działania na ciągach

`analysis/sklejanie_ciagow.py`, `results/sklejanie_ciagow.txt`, Lean: `RamseyCore/Gluing.lean`.
Suma rozłączna → dodawanie ciągów; iloczyn tensorowy → mnożenie wyraz po wyrazie; kartezjański → splot dwumianowy; leksykograficzny G[H] → ważony splot dwumianowy (rząd ≤ r₁+r₂−1). Wszystkie wzory zgadzają się z grafem.
Tylko G[H] mnoży klikę i zbiór niezależny: C5[C5] daje R(5,5)>25 (pełny dowód w Lean), C5[P17] daje R(7,7)>85 — dużo poniżej rekordów.
Graf Exoo ma nierozkładalny wielomian charakterystyczny, więc nie jest sumą ani sklejeniem grafów regularnych.

## 59. Które grafy krytyczne są „pierwsze”?

`analysis/pierwsze_grafy.py`, `results/pierwsze_grafy.txt`. „Pierwszy” = nierozkładalny wielomian charakterystyczny.
Rodzina symetryczna (nigdy pierwsza): C5, C13, Paley17, (3,4)/8, (3,6)/17, (3,9)/35, (4,4)/16 — także rekord R(6,6)>101 (Paley 101).
Rodzina pierwsza (większość): (3,7)/22 57/191, (4,5)/24 343/400 (próbka), (4,6)/35 21/37, (5,5)/42 212/328.
Hipoteza (oznaczona, nie wynik): jeśli (6,6) zachowuje się jak (5,5), graf krytyczny (6,6) leży powyżej Paleya 101 i jest „pierwszy”.

## 60. Test: dołożenie wierzchołka do rekordu symetrycznego

`analysis/dolozenie_wierzcholka.py`, `analysis/wymiana_wierzcholkow.py` (SAT, CaDiCaL), wyniki w `results/`.
Paley 101 → 102: niemożliwe (dołożenie 1 wierzchołka, wymiana 1–2). Kalibracja: cyrkulant 41 → 42 też niemożliwe, nawet przy wymianie do 9 wierzchołków — a graf na 42 istnieje. Metoda jest więc za słaba, by cokolwiek orzec o R(6,6); grafy K42 leżą daleko od cyrkulantu 41.

## 61. Symetryczny kawałek w grafach K42: 21 par

`analysis/symetrie_k42.py`, `analysis/iloraz21.py`, wyniki w `results/`. Z 328 grafów (po jednym z pary dopełniającej): 212 ma |Aut|=1 i są dokładnie tymi z nierozkładalnym wielomianem; 116 ma |Aut|=2 i rozkładalny wielomian 21×21.
Symetria to zawsze inwolucja bez punktów stałych (42 = 21 par), A=[[B,C],[C,B]], wielomian = char(B+C)·char(B−C) — sprawdzone dla wszystkich 116. Wszystkie 116 pochodzą z zaledwie 6 szkieletów 21-wierzchołkowych.
Wskazówka (hipoteza robocza) dla (6,6): graf na 102 = 2·51 z inwolucją bez punktów stałych.

## 62. Kalibracja: SAT z lustrem

`analysis/sat_lustro.py`, `results/sat_lustro_ocena.txt`. Kod poprawny (n=16 dla (4,4) znaleziony od razu). Przy 42 = 2·21 dla (5,5) solver nie znalazł grafu w 25 min, więc wersja dla 102 = 2·51 jest na razie poza zasięgiem — lustro samo nie wystarcza, potrzeba więcej struktury.

## 63. Literatura do §59–§62 (sprawdzone 20 XII 2026)

- **212 grafów z |Aut|=1 i 116 z jedną inwolucją bez punktów stałych** — to już opisali McKay i Radziszowski, *Subgraph counting identities and Ramsey numbers*, JCTB 69 (1997). U nich też: stopnie 19–22, hipoteza R(5,5)=43 i hipoteza, że grafów jest dokładnie 656 (Exoo się z nią nie zgadzał).
- **Widmo = spec(B+C) ∪ spec(B−C)** to znany lemat o 2-liftach (Bilu–Linial, arXiv:math/0312022, Lemat 3.1).
- **Wszystkie wartości własne różne ⇒ każdy automorfizm ma rząd 2** to twierdzenie Mowshowitza (1969).
- **Pangarić, Preprints.org 202611.1095 (XI 2026):** wspólne podgrafy w katalogu 656, czyli przełączenia krawędzi i bloki K4,4. Nie zajmuje się automorfizmami ani ilorazami.
- **Bez znalezionego odpowiednika:** (a) rozdział „pierwszy” = nierozkładalny wielomian ⇔ |Aut|=1 na całym katalogu, (b) 116 grafów z zaledwie 6 szkieletów 21-wierzchołkowych, (c) kalibracja SAT z lustrem. Punkt (a) to obserwacja na tym katalogu: nierozkładalność nie wynika ogólnie z braku symetrii.
- Metoda, którą znaleziono wszystkie 656 grafów: symulowane wyżarzanie Exoo, budowanie wierzchołek po wierzchołku (5812 przebiegów).

## 64. Połączenie ze starym repo: skąd bierze się Δ = 2

`analysis/para_delta2.py`, `results/para_delta2.txt`; dane Δ z `machura-ramsey-shadow-formula/05_EVIDENCE/R55_ALL_KNOWN_K42_DELTA_AUDIT.tsv`.
Δ = 2 mają tylko 2 klasy (linie 42 i 256 w r55_42some.g6). Obie są „pierwsze” (|Aut|=1), a przy tym są sąsiadami: mają 3 wspólne rdzenie 41-wierzchołkowe. Rdzeń H plus oba wierzchołki v, v' daje 43 wierzchołki z dokładnie 2 K5, a każda z tych K5 zawiera krawędź v–v'. Przeszkoda dla K43 jest więc lokalna: we wspólnym sąsiedztwie v, v' leżą dokładnie 2 trójkąty w kolorze krawędzi v–v'.

## 65. Typowanie przypadków: kryształ / mieszany / tylko asymetryczny

`analysis/typy_przypadkow.py`, `results/typy_przypadkow.txt`. A (kryształ): (3,3),(3,4),(3,5),(3,9),(4,4). B (mieszany): (3,6),(3,7),(4,5),(4,6). C (bez żadnego grafu Cayleya): tylko (5,5). **KOREKTA w §66: (3,6) i (3,7) też nie mają żadnego grafu krytycznego wierzchołkowo-przechodniego — należą do C, nie do B.** Typ nie rośnie monotonicznie — (3,9) wraca do A. „Pierwszy ⇔ |Aut|=1” nie jest prawem ogólnym (kontrprzykład w (3,6)).

## 66. Luka symetrii — korekta: (5,5) nie jest wyjątkiem

`analysis/luka_cyrkulant.c`, `results/luka_cyrkulant.txt`. Pełne przeszukanie cyrkulantów: luka 0 dla (3,3),(3,4),(3,5),(3,9),(4,4),(4,5); **luka 1 dla (3,6), (3,7), (3,8) i (5,5)**; dla (4,6) najlepszy cyrkulant ma 33, rekord 35. Dawna hipoteza H1 („γ=0 poza (5,5)”) jest fałszywa — tabela pomijała te przypadki. Brak ciasnych cyrkulantów w ogólności jest znany (Harborth–Krause 2003); tu policzone samodzielnie.
Typ C (żaden graf krytyczny nie jest wierzchołkowo-przechodni) na pełnych katalogach: (3,6), (3,7), (5,5).

## 67. Graf jak kostka Rubika: ruchy na kolorowaniu

`analysis/ruchy_kostki.py`, `results/ruchy_kostki.txt`. Każdy graf K42 ma tylko 2–8 „wolnych ruchów”, czyli zmian koloru jednej krawędzi bez tworzenia K5. Wszystkie 2040 takich ruchów wraca do katalogu 656, a 988 par klas łączy jeden ruch. Duży ruch (przełączenie Seidela przy wierzchołku) nigdy nie działa: 0 z 13 776.

## 68. Komutatory: katalog K42 jest zamknięty na zmiany ≤ 6 krawędzi

`analysis/komutatory.c`, `analysis/komutatory_check.py`, `results/komutatory.txt`. Przeszukano sekwencje 1–6 zmian koloru krawędzi od każdego z 328 grafów, z dowolnie złymi grafami pośrednimi i warunkiem, że każdy ruch trafia w powstałą K5. To 1,8·10¹⁰ węzłów; przeszukanie jest pełne (uzasadnienie w pliku wyników). Każdy końcowy graf (5,5) leży w katalogu 656. Wynik uzupełnia Lieby–McKay (2014, niepubl.): oni obejmują zmiany skupione na ≤ 5 wierzchołkach, a tu dowolne 6 krawędzi, nawet na 12 wierzchołkach.

## 69. Wyspy: ile poziomów trzeba sprawdzić?

`analysis/wyspy.py`, `results/wyspy.txt`. Przy ≤ 6 ruchach katalog rozpada się na 4 wyspy: 272, 40, 12 i 4 klasy. Znane grafy leżą więc od siebie dalej niż 6 ruchów, a brak nowych grafów w promieniu 6 nie wyklucza odległej, nieznanej wyspy. §68 jest dowodem lokalnej zamkniętości, a nie kompletności.

## 70. Silnik Rubika na rodzinach z pełnym katalogiem

`analysis/silnik_st.c`, `analysis/wyspy_st.py`, `results/wyspy_36.txt`, `results/wyspy_37.txt`, `results/wyspy.txt`. Wyniki: (3,6) to jedna wyspa przy 1 ruchu; **(3,7), katalog pełny, przy ≤ 6 ruchach ma nadal 6 wysp**. Silnik z promieniem 6 nie widzi więc wszystkiego nawet tam, gdzie znamy całą prawdę. Samotne wyspy w (3,7) to grafy najbardziej symetryczne (|Aut| 22, 10, 5, 4). W (5,5) grafy z Δ=2 leżą na różnych wyspach, a łączy je wymiana jednego wierzchołka, więc silnik potrzebuje też ruchu „wymień wierzchołek”.

## 71. Ruch „wymień wierzchołek” i dokładne Δ dla małych rodzin

`analysis/wymiana_wierzcholka.py`, `results/wymiana_55.txt`, `results/wymiana_37.txt`, `analysis/delta_male.py`, `results/delta_male.txt`.
(5,5): po dodaniu ruchu wierzchołkowego 4 wyspy łączą się w **jedną**; 15 281 dobudowań, 0 nowych grafów. (3,7), choć ma pełny katalog, nadal ma 6 wysp. Spójność (5,5) wynika częściowo ze sposobu, w jaki zbudowano katalog (ruchy wierzchołkowe), więc przykład (3,7) to ostrzeżenie: pełny katalog może mieć wyspy nieosiągalne tymi ruchami.
Dokładne Δ: (3,3)=2, (3,4)=1, (3,5)=4, (4,4)=12, (3,6)=3, (3,7)=2, (3,9)=8. Trzy wartości różnią się od tabeli w starym repo.

## 72. Wyspy — formalna definicja

`WYSPY_DEFINICJA.md`. Odległość krawędziowa (edycyjna) jest metryką na 𝓡(s,t,n). Wyspy przy promieniu r to klasy relacji równoważności „połączone ciągiem kroków ≤ r”, czyli składowe grafu progowego; razem tworzą kanoniczny dendrogram. Niezmiennik r* to promień, przy którym rodzina staje się jedną wyspą. Ruch wierzchołkowy odpowiada wspólnej „karcie” w sensie rekonstrukcji Ulama. Znane wartości: r*(3,6,17)=1, r*(3,7,22) ≥ 7.

## 73. r*(3,7) ≥ 8 — liczone na PC

`pc_run/` (silnik.exe + skrypt PowerShell), `analysis/wyspy_pc.py`, `pc_run/wyniki/`. Przy promieniu 7 rodzina (3,7) nadal ma 6 wysp, więc r*(3,7) ≥ 8. Poprawne sekwencje to często zamknięte cykle zmian krawędzi („kwadraty”, „sześciokąty”), czyli odpowiednik komutatorów. Głębokość 8 (PC, 20.12, 895 s) łączy 6 wysp w 4, więc **r\*(3,7) ≥ 9** (§74).

## 74. r*(3,7) ≥ 9 i szukanie z symetrią (Claude, 22.12.2026)

`research/claude/wyspy-37/`, `research/claude/symetria-37/`. Przy promieniu 8 wyspy (3,7) łączą się w 4 (182, 6, 2, 1 grafów); graf 188 (|Aut| = 22) nadal jest samotny, więc r*(3,7) ≥ 9. Szukanie SAT z narzuconą symetrią, bez użycia katalogu, odnajduje graf 188 w 0,8 s, a 1, 189, 190 w 172 s, czyli grafy, do których silnik nie dochodzi. Progi pięciokąta i wniosek o 4 pięciokątach: `research/claude/pieciokat-prog/`, gałąź `claude/lean-pieciokaty`.
