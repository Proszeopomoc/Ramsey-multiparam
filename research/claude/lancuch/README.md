# Graf rozciągnięty w łańcuch (27.12.2026)

Pomysł M. Machury: ustawić wierzchołki w jednej linii tak, by kolor krawędzi zależał (prawie) tylko od odległości w łańcuchu |i−j|.

## 1. Obserwacja: jak dobrze znane grafy dają się rozciągnąć (`lan.c`, wyżarzanie 4×400 000 kroków)
| | zgodność z łańcuchem |
|---|---|
| 328 grafów (5,5,42) | 74,0%–95,9%, średnio 82,6% |
| losowe o tych samych stopniach (60) | 73,3%–75,4%, średnio 74,1% |
- 320 z 328 grafów jest lepszych od **każdego** grafu losowego.
- Najlepszy jest graf nr 42 (95,9%), ten sam, który ma Δ = 2 we wzorze cienia. Drugi graf z Δ = 2 (nr 256) ma 85%, więc to raczej zbieg okoliczności.
- Łańcuchy wszystkich 328 grafów są różne, ale niektóre pary różnią się tylko w 1 z 41 pozycji.
- `full.txt` zawiera zgodność i łańcuch (R/B dla d = 1…41) dla każdego grafu.

## 2. Twierdzenie (z certyfikatem): łańcuch dokładny, `top.py`
Kolorowanie K_n, w którym kolor zależy **tylko** od |i−j| (macierz Toeplitza):
- n = 41: istnieje, czerwone odległości {4,6,7,8,9,11,12,14,18,20,21,23,27,29,30,32,33,34,35,37}. Sprawdzone niezależnie: 0 jednokolorowych K5.
- n = 42, 43, 44: **UNSAT, DRAT VERIFIED**.
Łańcuch na n zawiera łańcuch na n−1, więc nie ma go dla żadnego n ≥ 42.
Granica jest ta sama co dla okręgu (cyrkulantów): 41. Prawdziwe grafy (5,5,42) to łańcuch „z błędami”, zgodny w 74–96%.

## 3. Łańcuch z k błędami na 43 wierzchołkach (`bledy_gen.py`, CaDiCaL 3.1.1)
| k | wynik |
|---|---|
| 0 | UNSAT (DRAT VERIFIED w części 2) |
| 1 | UNSAT, 318 s (bez weryfikacji DRAT) |
| 2 | brak wyniku po 300 s |
Na 42 wierzchołkach znany graf ma około 35 błędów (4,1%). Każdy graf jest łańcuchem z najwyżej 451 błędami.
„Najmniejsza liczba błędów na 43” istnieje więc tylko wtedy, gdy R(5,5) > 43. Ten problem w pełnej skali jest tak samo trudny jak R(5,5).

## 4. Test hipotezy „4% błędów ↔ zakres 43–46” na innych rodzinach
Najlepsza zgodność z łańcuchem na n = R−1 (lub na największym znanym n):
| rodzina | n | stan wiedzy | najlepsza zgodność |
|---|---|---|---|
| (3,4) | 8 | R = 9 | 100% |
| (3,5) | 13 | R = 14 | 100% |
| (4,4) | 17 | R = 18 | 100% |
| (3,6) | 17 | R = 18 | 94,1% |
| (3,7) | 22 | R = 23 | **96,1%** |
| (3,9) | 35 | R = 36 | 85,6% |
| (5,5) | 42 | 43–46 | **95,9%** |
| (4,6) | 35 (37 grafów z „some”) | 36–40 | 79,7% |
**Obalone:** (3,7) ma prawie tę samą zgodność co (5,5) (96,1% wobec 95,9%), a wartość R(3,7) = 23 jest znana dokładnie.
(3,9) ma dużo więcej błędów (14,4%) i też jest znana dokładnie. Odsetek błędów nie koduje szerokości zakresu niepewności.
Uwaga: wyżarzanie daje dolne oszacowanie zgodności, a katalogi (4,6) i (5,5) to znane grafy, nie udowodnione pełne zbiory.

## 5. Klasy grafów i test „100% na znanych rodzinach” (`klasy.py`, `lan2.c`)
Definicje (liczone wyżarzaniem 150 000 kroków, więc są to dolne oszacowania):
- **zegarowy**: zgodność z kolorem zależnym od odległości na okręgu = 100% (cyrkulant)
- **łańcuchowy**: zgodność z kolorem zależnym od |i−j| = 100% (Toeplitz)
- **uporządkowany**: zgodność wyższa niż u każdego z 30 losowych grafów o tych samych stopniach
- **chaotyczny**: nieuporządkowany
- **symetryczny**: |Aut| > 1
- **prawie regularny**: różnica stopni (w jednym kolorze) ≤ 3
| rodzina | n | stan | grafów | stopnie | symetryczne | uporządkowane (łańcuch / zegar) |
|---|---|---|---|---|---|---|
| (3,4) | 8 | R=9 | 3 | 2–3 | 100% | 0% / 0% (graf rzadki, losowe też wysoko) |
| (3,5) | 13 | R=14 | 1 | 4 | 100% | 100% / 100% (cyrkulant) |
| (4,4) | 17 | R=18 | 1 | 8 | 100% | 100% / 100% (cyrkulant) |
| (3,6) | 17 | R=18 | 7 | 4–5 | 86% | 86% / 86% |
| (3,7) | 22 | R=23 | 191 | 4–6 | 26% | 54% / 68% |
| (3,9) | 35 | R=36 | 1 | 8 | 100% | **0% / 0%** |
| (5,5) | 42 | 43–46 | 328 | 19–22 | 35% | 75% / 93% |
| (4,6) | 35 | 36–40 | 37 | 11–16 | 43% | 3% / 5% |
Wniosek:
- Cechy „wzorcowe” (zegar, łańcuch, porządek, symetria) **nie** zachodzą w 100% nawet w rodzinach znanych dokładnie. Graf (3,9) na 35 jest pod tym względem chaotyczny, a (3,7) w większości niesymetryczny.
- Jedyna cecha z tej listy, która zachodzi wszędzie, to prawie regularne stopnie. Jest to cecha **wymuszona twierdzeniem**: stopień czerwony ≤ R(s−1,t)−1, a niebieski ≤ R(s,t−1)−1.
- Na takich wymuszonych cechach opierają się prawdziwe dowody górnych granic. Ich najmocniejsza wersja (Angeltveit–McKay) daje dla (5,5) granicę 46.

## 6. Rodzina (4,5), n = 24 (próbka 2000 z pełnego katalogu 352 366 grafów; e = 116…132 w całym katalogu)
- Łańcuch: 78,6%–97,5%, średnio 82,6%. Losowe o tych samych stopniach: 79,4%–82,3%. Uporządkowanych: 39%. Nadwyżka najlepszego: 0,86.
- Zegar: 77,5%–97,8%. Losowe: 77,9%–81,2%. Uporządkowanych: 52%. Nadwyżka: 0,88.
Nadwyżka porządku najlepszego grafu (0 = poziom losowy, 1 = idealny łańcuch):
| s \ t | 5 | 6 | 7 | 9 |
|---|---|---|---|---|
| 3 | 1,0 | 0,25 | 0,50 | 0,0 |
| 4 | **0,87** | 0,0 (otwarte) | | |
| 5 | 0,6–0,8 (otwarte) | | | |
(4,4) = 1,0. Nawet przy s = 4 porządek nie zależy w prosty sposób od t.

## 7. (4,5): dokładny zegar i łańcuch (pełny katalog, `cyrk45.py`, `top45.py`)
- Zegar: na 24 punktach 4 zbiory odległości S dają kolorowanie (4,5). Wszystkie są tym samym grafem z dokładnością do izomorfizmu. W pełnym katalogu 352 366 grafów jest **dokładnie 1** cyrkulant.
- Łańcuch (Toeplitz): istnieje dla n = 20…24 (SAT), w tym dla 24 = R(4,5) − 1.
Porównanie: dla (4,5) idealny zegar i łańcuch sięgają do samej granicy R − 1 = 24. Dla (5,5) oba kończą się na 41, czyli jeden punkt przed 42.
Ten jeden wyjątkowy graf to 1 na 352 366. Pozostałe są „rozmytymi” zegarami (zgodność 78–98%).
