# Czego brakuje do wyznaczenia R(5,5) (Claude, 30.12.2026, na prośbę M. Machury)

Cel: udowodnić R(5,5) = 43 (hipoteza McKaya–Radziszowskiego), czyli `Ramsey 5 5 43` i `¬ Ramsey 5 5 42`.

## Co jest w Lean (CI zielone, bez `sorry`)

| część | stan | twierdzenie / plik |
|---|---|---|
| dolna granica 43 | **bezwarunkowo** | `R55_not_42` (kolorowanie Exoo), R55Lower |
| górna ≤ 57 | **bezwarunkowo** | `R55_le_57`, Sieve57 |
| górna ≤ 50 | warunkowo: R(4,5) ≤ 25 | `R55_le_50`, Calosc |
| górna ≤ 46 | warunkowo: Angeltveit–McKay | `R55_window`, Calosc |
| **R(5,5) = 43** | warunkowo: pełność 656 (+ `Lean.ofReduceBool`) | `R55_of_complete`, Ext656 |
| R ≤ 43 ⇔ cztery pięciokąty | warunkowo: PentFree45_16 (DRAT) | `charge_seven_iff_pentagons`, Calosc |
| hipotetyczny K43: stopnie 18–24, trójkąty 2860–3053, ≥ 114 krawędzi z x ≥ 10 | warunkowo: R(4,5) ≤ 25 | Warstwy43, Krawedzie114 |
| energia ≥ 2 (dwie różne jednobarwne K5 w każdym K43) | warunkowo: pełność 656 | `energia2`, Energia2 |
| teoria luzu i izolacji | bezwarunkowo, ogólnie | Miekkie, Luz, DwieTwarde, Parzystosc, Odleglosc4 |
| zerowy ładunek ⇒ zamrożenie, odległość ≥ 4 | bezwarunkowo (nie dotyczy (5,5): ładunek 4–7) | ZeroLadunek, Odleglosc4 |

## Brakujące ogniwa (od najtrudniejszego)

1. **Pełność katalogu (5,5,42)** albo bezpośredni dowód, że nie ma dobrego K43. Problem otwarty na świecie.
   Nasze próby: SAT warstwami (stopień 24) — za ciężki; SAT z czterema pięciokątami — 8/8 przypadków > 20 000 s.
2. ~~R(4,5) ≤ 25 w Lean~~, ~~R(5,5) ≤ 46 w Lean~~ — **to nie są luki** (decyzja 30.12.2026). R(4,5) = 25 (McKay–Radziszowski 1995,
   HOL4: Gauthier–Brown 2024) i R(5,5) ≤ 46 (Angeltveit–McKay 2024) to uznane wyniki: cytujemy je i podajemy w Lean jako jawny
   parametr (`h45 : Ramsey 4 5 25`), bez nowego aksjomatu. Ponowne liczenie (~950 dni CPU w HOL4) usunęłoby tylko cytat i nic
   nie daje dla R(5,5). `PLAN_R45.md` zostaje jako opcja, nie jako zadanie.
3. **Drobne — zrobione 30.12.2026:** ✅ `Krawedzie114` (≥ 114 krawędzi z x ≥ 10); ✅ `Zapas43` (tożsamość excess dla każdego
   kolorowania K43 + niesprzeczność jej warunków koniecznych); ✅ `Izolacja4` (zerowy ładunek: różne dobre kolorowania różnią się
   na ≥ 4 krawędziach); ✅ `Energia2` (pełność 656 ⇒ każde kolorowanie K43 ma ≥ 2 różne jednobarwne K5; 328 dowodów LRAT).

5. **Zrobione 31.12.2026:** ✅ `Rdzen` (rdzeń, kostki jako kompleksy niezależności, zarodki, odporność lodu; bez `sorry`, standardowe
   aksjomaty); ✅ `Lokalna656` — pełność lokalna: każde dobre K42 zgodne z jednym z 6 zarodków na jego krawędziach zamrożonych jest
   w katalogu (532 przypadki, `native_decide`). Brakujące ogniwo 1 bez zmian: twierdzenie, że **każde** dobre K42 ma rdzeń jednego
   z tych zarodków (lub inną wymuszoną cechę) — tego nie umiemy.

6. **Zrobione 31.12.2026:** ✅ `Deficyt` — w każdym wierzchołku a + b = ładunek (dla (5,5): 7 przy 42, 6 przy 43); twarde krawędzie
   na brzegu okna; krawędź miękka ma dodatni deficyt. ✅ `Redukcja43` — R(5,5) ≤ 43 wynika z czterech zdań `BrakStopnia43 k`
   dla k = 21, 22, 23, 24 (żadne dobre K43 nie ma wierzchołka czerwonego stopnia k). **Brakujące ogniwo jest teraz dokładnie tymi
   czterema zdaniami**, a po `brak42_do_43` / `redukcja42_43`: `BrakStopnia43 21`, `BrakStopnia43 22`, `BrakStopnia42 23`, `BrakStopnia42 24`
   (dwa ostatnie dotyczą już K42: żadne dobre K42 nie ma wierzchołka czerwonego stopnia 23 ani 24; w znanym katalogu stopnie są 19–22). Dla k = 24 czerwone sąsiedztwo jest grafem z pełnego katalogu (4,5,24) (352 366 grafów).

7. **Mapa drogi do R(5,5) = 43 (31.12.2026).** Aktualny stan i wszystkie wątki: `MAPA_DOWODU.md`. Z `redukcja42_43` zostają cztery zdania; każde jest prawdziwe albo fałszywe,
   potrzebne są wszystkie cztery (fałsz któregokolwiek = istnieje dobre K43):

   | zdanie | czerwone sąsiedztwo | niebieskie | (a, b) | co trzeba |
   |---|---|---|---|---|
   | `BrakStopnia42 24` | (4,5,24) — pełny, pewny katalog | (5,4) na 17 | (0,7) | sklejanie z certyfikatami UNSAT (pilot w toku) |
   | `BrakStopnia42 23` | (4,5,23) — brak publicznego katalogu | (5,4) na 18 | (1,6) | wygenerować katalog albo prawo wykluczające a = 1 |
   | `BrakStopnia43 22` | (4,5,22) | (5,4) na 20 | (2,4) | nowe prawa strukturalne przed sklejaniem |
   | ~~`BrakStopnia43 21`~~ | (4,5,21) | (5,4) na 21 | (3,3) | ✅ **zamknięte parzystością** (`Stopien21.brak21`): bez stopni 22–24 (i 18–20 z dopełnienia) każdy wierzchołek K43 ma stopień 21, a 43·21 = 903 jest nieparzyste |

   ✅ `Stopien21.redukcja_parzystosc`: R(5,5) ≤ 43 wynika z **trzech** zdań — `BrakStopnia42 24`, `BrakStopnia42 23`, `BrakStopnia43 22`
   (lemat o uściskach dłoni `suma_stopni_parzysta`; obserwacja z notatek M. Machury w opracowaniu GPT, dowód Claude).
   ✅ `Swiadek`: świadkowie twardości przy stopniu 24, pojemność czerwonego trójkąta ≤ 3, sprzeczność pary.
   ✅ `Maksymalne` (argument ekstremalny z opracowania GPT): każde dobre kolorowanie rozszerza się do maksymalnego (wszystkie niebieskie
   twarde, `istnieje_maksymalne`); świadek z samej twardości (`swiadek_z_twardosci`); `redukcja_maksymalna`: wystarczą trzy zdania
   `BrakTwardego43 22/23/24` — o kolorowaniach K43 ze wszystkimi niebieskimi krawędziami twardymi (wynikają ze zwykłych: `brak_do_twardego`).
   ✅ `Kaskada`: przełożenie zmienia stopień o ±1 (`stopien_po_flipie`); wykluczony stopień k+1 ⇒ niebieskie przy stopniu k twarde,
   wykluczony k−1 ⇒ czerwone twarde; `kaskada42_23` (stopień 23 dostaje świadków po wykluczeniu 24); `warstwy_20_22` (po 23, 24 — trzy warstwy);
   `most_20_22` (krawędź między warstwami 20 i 22 twarda w obu kolorach). Baza kaskady: stopień 24, czyli |B| = 17 — otwarte.
   ✅ `Czworka` (propozycja GPT): wystarczy wykluczyć stopień 24 w K43; tam B ma 18 wierzchołków, z R(4,4) = 18 zawiera czerwoną K4,
   więc `PrzypadekII` (K42, stopień 24, czerwona K4 w B) ⇒ `BrakStopnia43 24`; kryształ (4,4,17) jako B niepotrzebny. Tabela przecięć
   (`sklej_czerwone`, `trzy_bez_krawedzi`, `czworka_bez_wspolnego`). `redukcja_czworka`: R(5,5) ≤ 43 z `PrzypadekII`, `BrakStopnia42 23`, `BrakStopnia43 22`.
   Kontrola: odpowiednik przypadku II istnieje w (4,5,24) (R(3,4) = 9) — otwarte pozostaje samo `PrzypadekII`.

   Sklejanie = przeszukiwanie z certyfikatami (UNSAT → LRAT → Lean), obudowane twardymi definicjami i twierdzeniami (`Deficyt`,
   `Rdzen`, `Redukcja43`). Równolegle budujemy algebrę zbiorów kolorowań (`Zbiory`): każdy warunek = zbiór, każde twierdzenie = zawieranie; cel: Dobre 43 = ∅
   (`pusty_iff`). Nie zakładamy z góry, czy da się dojść bez obliczeń — rozstrzyga Lean.

## Udowodnione ślepe uliczki (nie da się nimi dojść do 43)

- tożsamość zliczająca (Goodman + krawędzie sąsiedztw): zapas ≥ 14,5 na wierzchołek przy 43, nie wyklucza n ≤ 48;
- „hipoteza 15” w wersji średniej = przeformułowanie nieistnienia; w wersji lokalnej fałszywa (min δ = 11 przy 42);
- wierzchołek „dołączony do połowy”: zawsze brak ≤ 1 (kopia wierzchołka);
- „rozszerzenie wymaga luzu”: fałsz, (4,4,16) ma L1 = 0 i rozszerza się do P17 (2 niezależne programy);
- wymiany w pętli nie niosą luzu szkła ((5,5,42): średnio 0,10);
- oszacowanie wyżarzone (pierwszy moment): daje 30 dla (5,5), kalibracja byłaby dopasowaniem.

## Najbardziej realny następny krok

**Pełność w otoczeniu** (w duchu niepublikowanego wyniku Lieby'ego–McKaya, cytowanego w arXiv:1703.08768): każde dobre
K42 mające duży wspólny podgraf indukowany z grafem katalogu należy do katalogu. Mamy już: 1 002 454 rozszerzenia „40+2” bez
nowego grafu. Kolejne poziomy (39, 38, 37 wspólnych wierzchołków) to dobrze zdefiniowane zadania SAT, które da się dzielić na
zadania Actions, a każdy certyfikat UNSAT sprawdzić w Lean tak jak w Ext656. To nie dowodzi R(5,5) = 43, ale zawęża, gdzie
mógłby się kryć brakujący graf.
