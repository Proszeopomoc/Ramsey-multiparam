# Ramsey i sploty: jednokolorowe spleciona cykle i trójkąty (25.12.2026, Claude)

Pytanie M. Machury: pokoloruj krawędzie K_n na czerwono i niebiesko, a potem ułóż graf w R³ dowolnie.
Od jakiego n zawsze powstaje para splecionych cykli (albo trójkątów) w jednym kolorze?

## Redukcja: kolory się rozdzielają
Splot dwóch czerwonych cykli zależy tylko od czerwonych łuków. Gdy oba kolory mają osobno ułożenia bez splotu,
można je złożyć: izotopia przenosi wierzchołki jednego ułożenia na wierzchołki drugiego,
a drobne przesunięcie usuwa przecięcia czerwone–niebieskie i nie zmienia splotów wewnątrz koloru.
Pytanie jest więc czysto kombinatoryczne: od jakiego n któryś kolor jest zawsze IL
(intrinsically linked, czyli ma minor z rodziny Petersena; Robertson–Seymour–Thomas)?

## Wersja z cyklami: M = 11 (wynik ZNANY)
- Własne oszacowanie: Mader (graf bez minora K6 ma ≤ 4n−10 krawędzi) daje M ≤ 15,
  a rozkład na dwa grafy apex daje M ≥ 11.
- Literatura: Naimi, Odeneal, A. Pavelescu i E. Pavelescu (2022, arXiv:2108.12946) rozwiązali to jako
  „problem dopełnienia”: K10 jest bi-apex, a dla 11 wierzchołków dopełnienie każdego z 710 maksymalnych grafów nIL jest IL
  (dowód komputerowy). Stąd **M = 11**. Autorzy nie podają interpretacji ramseyowskiej; to nasze ujęcie.

## Wersja z trójkątami: T (otwarte w tym sformułowaniu)
- T ≥ 11, bo w kolorowaniu bi-apex K10 nie ma żadnego splotu.
- T ≤ R(6,6) ≤ 160, bo jednokolorowe K6 wymusza spleciona trójkąty (Conway–Gordon).
- W rodzinie Petersena tylko K6 wymusza splot dwóch trójkątów (K3,3,1 wymusza trójkąt z czworokątem, a Petersen nie ma trójkątów).
  Jeśli każdy graf wymuszający splot trójkątów zawiera K6, to **T = R(6,6)**: topologia nie upraszcza problemu, tylko wraca do Ramseya.
- Otwarte pytanie (sprawdzalne): czy istnieje graf bez K6, w którym każde ułożenie ma spleciona trójkąty?
Status: rozumowanie niezweryfikowane formalnie; wersja z cyklami potwierdzona literaturą.

## Wynik (25.12.2026): istnieją grafy bez K6, które wymuszają splot trójkątów
Kryterium (`tl.py`, w duchu Conwaya–Gordona): λ(G) = Σ lk mod 2 po parach rozłącznych trójkątów.
λ jest niezmiennikiem ułożenia, gdy dla każdej pary rozłącznych krawędzi e, f liczba par rozłącznych trójkątów
(T1 ∋ e, T2 ∋ f) jest parzysta, bo zmiana skrzyżowania e z f zmienia sumę o tę liczbę.
Wtedy λ liczymy w jednym ułożeniu prostoliniowym. λ = 1 oznacza, że każde ułożenie ma splecioną parę trójkątów.
Kontrola: K6 daje λ = 1. Każdy wynik sprawdzono też na 3 losowych ułożeniach (`chk.py`) i zawsze wychodzi to samo λ.
| graf | wierzchołki | największa klika | λ |
|---|---|---|---|
| K6 | 6 | 6 | 1 |
| K7 − trójkąt = K(3,1,1,1,1) | 7 | 5 | **1** |
| K(3,3,2) | 8 | **3** | **1** |
| K(3,3,1,1) | 8 | 4 | 1 |
| K(3,3,3) | 9 | 3 | 1 |
| K(2,2,2,2), K(2,2,2,1), K(4,4,1,1) | – | – | kryterium nie działa |
| K(3,3,3,1) | 10 | 4 | 0 (kryterium nie rozstrzyga) |
Wniosek: przypuszczenie „wymusza splot trójkątów ⇔ zawiera K6” jest **fałszywe**. K(3,3,2) nie ma nawet K4.
Stąd T ≤ R(K(3,3,2), K(3,3,2)), a ta liczba jest dużo mniejszym problemem niż R(6,6).
Wiadomo, że R(K(3,3,2)) ≥ R(K(3,3)) = 18, a T ≥ 11.
Status: NIEZWERYFIKOWANE niezależnie; nie znalazłem tego wyniku w literaturze.
Dalej: oszacować R(K(3,3,2)) (SAT), poszukać mniejszych grafów wymuszających i ustalić T.

## R(K(3,3,2)) ≥ 37 (25.12.2026)
`szuk.c` (wyżarzanie) znalazł 2-kolorowania K_n bez jednokolorowego K(3,3,2) dla n = 18, 20, …, 36.
Dla n = 40 nie znalazł (koszt 94 po 300 000 krokach).
Świadków dla n = 24, 32 i 36 sprawdzono niezależnie (`spr.py`, networkx GraphMatcher, inny algorytm).
Świadek dla 36 jest w `swiadek_K332_n36.txt`. Wniosek: **R(K(3,3,2), K(3,3,2)) ≥ 37**.
Uwaga: to DOLNA granica, więc nie poprawia górnej granicy T. Mamy 11 ≤ T ≤ min(R(K(3,3,2)), R(6,6)).
Do T < R(6,6) brakuje dowodu R(K(3,3,2)) < R(6,6), czyli górnej granicy, najlepiej poniżej 102.

## Bezpośredni argument topologiczny dla T (25.12.2026): lemat o rozdzieleniu
Pomysł: zamiast szukać jednokolorowego grafu wymuszającego, policzyć Λ = Σ lk mod 2 po wszystkich parach
rozłącznych trójkątów jednokolorowych w tym samym kolorze (RR i BB) w całym pokolorowanym K_n.
**Lemat (prosty dowód).** Zmiana skrzyżowania krawędzi czerwonej z niebieską nie zmienia Λ,
bo żadna para RR ani BB nie zawiera obu tych krawędzi. Zmiana skrzyżowania dwóch czerwonych krawędzi zmienia tylko część czerwoną.
Λ jest więc niezmiennikiem dokładnie wtedy, gdy oba kolory osobno spełniają kryterium, a Λ = Λ_R + Λ_B.
Stąd mieszanie kolorów nic nie daje: Λ = 1 wymaga koloru, który sam jest „parzystościowo wymuszający”.
**Sprawdzenie (`wzorce.py`):** wszystkie 2-kolorowania K6 (32 768) i K7 (2 097 152).
Na K6 wymusza tylko jednokolorowe K6. Na K7 jest 16 klas wymuszających i każda zawiera jednokolorowe K6 albo K7 − trójkąt.
Brak wzorców mieszanych, zgodnie z lematem.
Wniosek: przy tym niezmienniku T sprowadza się do liczby Ramseya rodziny grafów wymuszających (K6, K7 − K3, K(3,3,2), …).
Świadek na 36 wierzchołkach bez K(3,3,2) zawiera jednokolorowe K6, więc nie ogranicza tej rodziny.
Brakuje górnej granicy dla rodziny (teoria) albo nowego niezmiennika, który miesza kolory.
