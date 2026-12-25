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
