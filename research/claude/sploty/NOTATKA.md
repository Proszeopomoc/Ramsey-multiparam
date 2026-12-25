# Notatka robocza: jednokolorowe spleciona trójkąty (25.12.2026)
Autorzy: M. Machura (pytanie i kierunek), Claude (obliczenia i dowody). Status: ROBOCZE, do niezależnej weryfikacji.

## 1. Definicje
- Graf G jest **TIL** (triangle-intrinsically-linked), gdy każde ułożenie G w R³ zawiera dwa rozłączne trójkąty o niezerowym współczynniku splotu.
- **T** = najmniejsze n takie, że dla każdego 2-kolorowania krawędzi K_n i każdego ułożenia K_n w R³
  istnieją dwa rozłączne, spleciona trójkąty jednego koloru.
- **M** = to samo dla dowolnych rozłącznych cykli.

## 2. Redukcja (kolory się rozdzielają)
Splot cykli jednego koloru zależy tylko od łuków tego koloru. Ułożenia obu kolorów można złożyć
(izotopia przenosi wierzchołki, drobne przesunięcie usuwa przecięcia czerwone–niebieskie).
Stąd T = najmniejsze n, przy którym w każdym 2-kolorowaniu któryś kolor jest TIL.
Analogicznie M odpowiada grafom IL.

## 3. Znane: M = 11
Naimi, Odeneal, A. Pavelescu, E. Pavelescu (arXiv:2108.12946, 2022): K10 jest bi-apex, a dla n ≥ 11 każdy graf nIL ma dopełnienie IL.
W języku Ramseya daje to M = 11; autorzy tak tego nie formułują.

## 4. Twierdzenie: K(3,3,2) jest TIL (nie ma nawet K4)
Części A = {a1, a2, a3}, B = {b1, b2, b3}, C = {c1, c2}. Każdy trójkąt ma po jednym wierzchołku z A, B i C.
Rozłączna para trójkątów to (ai bj c1, ak bl c2) z i ≠ k, j ≠ l, czyli **36 par**.
Niech λ = Σ lk mod 2 po tych 36 parach.

**Niezmienniczość (rachunek ręczny).** Zmiana skrzyżowania rozłącznych krawędzi e, f zmienia λ o liczbę par (T1 ∋ e, T2 ∋ f).
- e = ai bj, f = ak bl: 2 pary (c1/c2 można zamienić).
- e = ai c1, f = ak c2: 3·2 = 6 par.
- e = ai c1, f = ak bl: 2 pary (wybór bj, j ≠ l).
- e = ai c1, f = bl c2: 2·2 = 4 pary.
- e = ai bj, f = bl c1: 2 pary (wybór ak, k ≠ i).
- pozostałe przypadki są symetryczne.
Wszystkie liczby są parzyste, więc λ nie zależy od ułożenia.

**Wartość.** Ułożenie prostoliniowe z `k332.py` (współrzędne całkowite w pliku) ma **dokładnie jedną** spleciona parę:
(a1 b2 c1, a3 b1 c2), lk = −1. Wynik sprawdzono dwiema metodami: przecięcie odcinka z trójkątem (`tl.py`)
i całką Gaussa (`gauss.py`). Stąd λ = 1 i każde ułożenie ma nieparzystą liczbę splecionych par trójkątów. ∎
Tak samo TIL są: K6 (Conway–Gordon), K7 − trójkąt, K(3,3,1,1) i K(3,3,3) (`chk.py`).
Literatura: przegląd Naimiego (arXiv:2006.07342) nie wymienia K(3,3,2) ani splotów trójkątów jako osobnego tematu.

## 5. Lemat o rozdzieleniu kolorów
Suma parzystości splotów par RR i BB w pokolorowanym K_n jest niezmiennikiem wtedy i tylko wtedy, gdy każdy kolor osobno spełnia kryterium.
Kryterium parzystości nie wymusza więc niczego „wspólnie” przez oba kolory.
Sprawdzono wszystkie kolorowania K6 i K7 (`wzorce.py`): nie ma wzorców mieszanych.

## 6. Granice
11 ≤ T ≤ min(R(6,6), R(K(3,3,2)), R(K7−K3), …). Do tego R(K(3,3,2)) ≥ 37 (świadek na 36 wierzchołkach, sprawdzony dwiema metodami).

## 7. Pytania otwarte
1. Charakteryzacja grafów TIL. Czy istnieje mała lista minimalnych grafów TIL, jak rodzina Petersena dla IL?
2. Dokładna wartość T, albo choćby T < R(6,6).
3. Wersja prostoliniowa (Negami 1991: istnienie przy dowolnym kolorowaniu, bez dokładnych wartości).
4. Niezmiennik mieszający kolory (pełne liczby splotu zamiast parzystości, sploty trójkąt–czworokąt).

## 8. Związek z grafami (5,5,42)
`lic.c`: każdy z 328 grafów (5,5,42) ma w **obu** kolorach tysiące kopii K(3,3,2) (np. 5096 i 2850).
Wniosek: każde ułożenie w R³ dowolnego ekstremalnego kolorowania dla R(5,5) ma spleciona trójkąty czerwone i spleciona trójkąty niebieskie.
Grafy Ramseya unikają jednokolorowego K5, ale nie unikają topologii. Nie zmienia to wartości R(5,5).

## 9. Wszystko sprowadzone do liczenia punktów na jednym płaskim rysunku (pomysł M. Machury „S–O do jednego punktu”)
W rzucie na płaszczyznę lk(T1, T2) = ½ Σ znaków skrzyżowań krawędzi T1 z krawędziami T2.
Po zsumowaniu po wszystkich 36 parach: Σ lk = ½ Σ_c ε_c · N(e, f), gdzie c przebiega skrzyżowania rozłącznych krawędzi e, f na rysunku.
Modulo 2 znaki ε nie mają znaczenia, a N(e, f) ∈ {2, 6, 2, 4, 2} (sekcja 4), więc:
**λ ≡ liczba skrzyżowań typu o nieparzystym N/2 (N = 2 albo 6) (mod 2).**
Skrzyżowania typu ai c1 – bl c2 (N = 4) się nie liczą.
Wniosek czysto płaski: **każdy rysunek K(3,3,2) na płaszczyźnie (w położeniu ogólnym) ma nieparzystą liczbę skrzyżowań „nieparzystego typu”**,
bo to właśnie oznacza λ = 1.
Kontrola (`rzut.py`): rzut ułożenia z sekcji 4 daje 25 skrzyżowań rozłącznych krawędzi i Σ lk = 11 przy dowolnych orientacjach. 11 jest nieparzyste, zgodnie z λ = 1.
