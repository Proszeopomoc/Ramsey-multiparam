# Blueprint: ładunki, sklejanie i frustracja w liczbach Ramseya (Lean 4 core, bez Mathlib)

Claude, 28.12.2026, dla M. Machury i każdego, kto będzie formalizował albo weryfikował.
Cel: zamienić ścisłą część obrazu „fizycznego” (ładunki, idealne sklejenie, frustracja) w twierdzenia sprawdzone przez Lean.
Każdy punkt ma: zdanie po polsku, zapis w Lean (nazwa i plik), zależności, szkic dowodu i status.

Budowanie: `cd lean && lake build`. Toolchain: `leanprover/lean4:v4.35.0`, sam Lean core bez Mathlib.
Kontrola aksjomatów: `#print axioms NAZWA` pokazuje wyłącznie `[propext, Classical.choice, Quot.sound]`, a brak `sorryAx` oznacza brak luk.

## 0. Słownik: jak w Lean zapisane są pojęcia z rozmowy
| pojęcie | w Lean | plik |
|---|---|---|
| kolorowanie K_n | `red : Nat → Nat → Bool` z `Symm red` | `Recursion.lean` |
| zbiór wierzchołków | `V : List Nat` z `V.Nodup` | `Recursion.lean` |
| czerwona / niebieska klika rozmiaru k w V | `HasRed red V k` / `HasBlue red V k` | `Recursion.lean` |
| R(s,t) ≤ m | `Ramsey s t m` (każde kolorowanie ≥ m wierzchołków ma czerwoną K_s albo niebieską K_t) | `Recursion.lean` |
| R(s,t) > m | `¬ Ramsey s t m` | – |
| czerwone / niebieskie sąsiedztwo v | `redNbhd red V v` / `blueNbhd red V v` | `Sklejanie.lean` |
| ładunek c(s,t) = R(s−1,t) + R(s,t−1) − R(s,t) | (jeszcze nie: patrz punkt L6) | – |

Konwencja indeksów: twierdzenia mówią o (s+1, t+1), żeby uniknąć odejmowania w ℕ. Sąsiedzi to (s, t+1) i (s+1, t).

## 1. Twierdzenia gotowe (zbudowane, bez luk)
| # | zdanie | Lean | plik | status |
|---|---|---|---|---|
| L1 | R(s+1,t+1) ≤ R(s,t+1) + R(s+1,t) (wzór dodawania; ładunek ≥ 0) | `ramsey_step` | `Recursion.lean` | ✔ |
| L2 | okno stopni: przy braku czerwonej K_{s+1} i niebieskiej K_{t+1} czerwonych sąsiadów jest mniej niż R(s,t+1), niebieskich mniej niż R(s+1,t) | `red_degree_window`, `blue_degree_window` | `Recursion.lean` | ✔ |
| L3 | lemat o uściskach dłoni: suma czerwonych stopni jest parzysta | `handshake` | `Parity.lean` | ✔ |
| L4 | Greenwood–Gleason: oba sąsiednie R parzyste ⇒ ładunek ≥ 1 („frustracja na nieparzystej sieci”) | `ramsey_step_parity` | `Parity.lean` | ✔ |
| L5a | **wymuszona regularność**: na n = a+b−1 wierzchołkach bez czerwonej K_{s+1} i niebieskiej K_{t+1} każdy wierzchołek ma dokładnie a−1 czerwonych i b−1 niebieskich sąsiadów | `forced_regular` | `Sklejanie.lean` | ✔ nowe |
| L5b | sąsiedztwa są „dobre”: czerwone nie ma czerwonej K_s ani niebieskiej K_{t+1}; niebieskie nie ma czerwonej K_{s+1} ani niebieskiej K_t | `redNbhd_good`, `blueNbhd_good` | `Sklejanie.lean` | ✔ nowe |
| L5c | świadek: lista bez czerwonej K_s i niebieskiej K_t daje ¬ Ramsey s t (długość) | `not_ramsey_of_witness` | `Sklejanie.lean` | ✔ nowe |
| L5 | **„ładunek 0 = idealne sklejenie”** (kierunek konieczny): na granicy sumy każde sąsiedztwo ma rozmiar dokładnie a−1 / b−1 i jest świadkiem R(s,t+1) > a−1 oraz R(s+1,t) > b−1 | `perfect_gluing` | `Sklejanie.lean` | ✔ nowe |
| L5-ex | przykład (3,5): każde dobre kolorowanie 13 wierzchołków ma stopnie 4 / 8, a sąsiedztwa są świadkami R(2,5) > 4 i R(3,4) > 8 | `R35_crystal` | `Sklejanie.lean` | ✔ nowe |
| L7 | Goodman (liczba jednokolorowych trójkątów ze stopni) | `Goodman.lean` | `Goodman.lean` | ✔ (wcześniej) |
| L6 | **tożsamość ładunków**: F = W − Q c, gdzie W to wagi Pascala (pierwszy człon), a Q c to ładunki rozprowadzone tą samą rekurencją (drugi człon) | `charge_identity` | `Ladunki.lean` | ✔ nowe |
| L6a | pierwszy człon dla (5,5): W 4 4 = 70 | `W44` | `Ladunki.lean` | ✔ nowe |
| L6b | (5,5) w pełnej postaci: 70 − Σ_{i,j<4} C((3−i)+(3−j), 3−i) · c i j | `R55_charge_form` | `Ladunki.lean` | ✔ nowe |
| L6c | **„70 − 6 − 14 − c”**: przy ładunkach mniejszych liczb (1 dla R(3,4), 7 dla R(4,5), pozostałe 0) zostaje jedna niewiadoma c 3 3 = ładunek R(5,5) | `R55_one_unknown` | `Ladunki.lean` | ✔ nowe |

Zależności: L5a ← L2 + `red_blue_split` + `len_others`; L5 ← L5a + L5b + L5c; L4 ← L5a + L3.
Uwaga: L5a był wcześniej ukryty w dowodzie L4. Teraz jest osobnym lematem.

## 2. Następne kroki (kolejność od najprostszego)
**L6 (zrobione 28.12.2026: `Ladunki.lean`, aksjomaty tylko `propext`, `Quot.sound`). Tożsamość ładunków.** Zamiast sumy podwójnej Lean używa rekurencyjnej postaci drugiego członu Q c (ta sama rekurencja co W, ze źródłem c), dzięki czemu dowód to krótka indukcja. Postać jawną z sumą sprawdzono dla (5,5) w `R55_charge_form`. Oryginalny opis: Dla dowolnej funkcji F : ℕ → ℕ → ℤ z F 0 b = F a 0 = 1 definiujemy
c a b = F a (b+1) + F (a+1) b − F (a+1) (b+1) oraz wagi Pascala W 0 b = W a 0 = 1, W (a+1)(b+1) = W a (b+1) + W (a+1) b. Teza:
F a b = W a b − Σ_{i<a} Σ_{j<b} c i j · W (a−1−i) (b−1−j).
Szkic: indukcja po a+b; krok (a+1,b+1) rozkłada się na sumę tez dla (a,b+1) i (a+1,b) minus c a b. Wymaga lematów o przesuwaniu sum skończonych (własne, bo bez Mathlib).
Sens: R(s,t) = F(s−1,t−1). Dla (5,5): 70 − 6 − 14 − c(5,5), czyli cała niewiadoma to jeden ładunek. Trudność: średnia (sumy po prostokącie).

**Uwaga do L6c:** ładunki w hipotezach są poprawnymi wartościami dla prawdziwych R (sprawdzone numerycznie: c(1,2) = c(2,1) = 1, c(2,3) = c(3,2) = 7, pozostałe 0). Lean nie zna jeszcze dokładnych wartości R jako funkcji. Powiązanie F a b = R(a+1, b+1) wymagałoby udowodnienia w Lean obu granic dla R(3,4), R(3,5), R(4,4) i R(4,5); trzy pierwsze są w `Exact.lean`.

**L8. Wniosek z L5 dla dokładnych wartości.** Jeśli R(s,t+1) = a i R(s+1,t) = b dokładnie, a R(s+1,t+1) = a+b (ładunek 0), to istnieje kolorowanie a+b−1 wierzchołków, w którym każde sąsiedztwo jest **ekstremalne**: ma a−1 = R(s,t+1)−1 wierzchołków.
Formalnie wynika z L5 po zdefiniowaniu `IsR s t r := Ramsey s t r ∧ ¬ Ramsey s t (r−1)`. Trudność: mała.

**L9. Kierunek odwrotny dla konkretnych przypadków** (budowa kryształu): C13(1,5) daje R(3,5) > 13, Paley 17 daje R(4,4) > 17. Wzorzec jest w `Exact.lean` (`not_ramsey` z certyfikatem `circ`). Ogólnego kierunku odwrotnego nie ma: istnienie idealnego sklejenia trzeba za każdym razem pokazać grafem.

## 3. Czego nie formalizujemy (i dlaczego)
Pomiary z `research/claude/sygnal`, `panel`, `zarodki` (porządek widma, kruchość, skok fazowy, włókna, struktura antypodalna) to obserwacje statystyczne na skończonych zbiorach danych, a nie twierdzenia.
Ich rola to wskazywać, które zdania warto udowadniać. Na przykład hipoteza H6 (brak antypodów przy 43) musiałaby najpierw dostać ścisłe sformułowanie, zanim w ogóle można ją wpisać do Lean.

## 4. Jak sprawdzić niezależnie
1. `lake build` bez błędów.
2. `#print axioms RamseyCore.perfect_gluing` daje tylko trzy standardowe aksjomaty.
3. Obliczeniowa zgodność z L5 na prawdziwych grafach: dla C13(1,5) i Paley 17 każdy wierzchołek ma sąsiedztwa o rozmiarach 4 / 8 i 8 / 8, a sąsiedztwa są dobre (skrypt w `research/claude/KATALOG_FIZYKA_I_WZORY.md`, punkt A4).


## Całość
Połączenie wszystkich części, z podziałem na klocki / GPT / nasze i z odpowiedzią o c(5,5): [CALOSC.md](CALOSC.md), plik `RamseyCore/Calosc.lean`.
