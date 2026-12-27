# Panel wszystkich rodzin 2 ≤ s ≤ t ≤ 10 (27.12.2026)

## 1. Stan wiedzy (Radziszowski DS1.18, 2026; tabele Ia/Ib; dla s ≥ 7 wyciąg z PDF, możliwe przesunięcie kolumn)

| s\t | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 3 |  | 6 | 9 | 14 | 18 | 23 | 28 | 36 | 40–41 |
| 4 |  |  | 18 | 25 | 36–40 | 49–58 | 59–79 | 73–105 | 92–135 |
| 5 |  |  |  | 43–46 | 59–85 | 80–133 | 101–193 | 133–282 | 149–381 |
| 6 |  |  |  |  | 102–160 | 115–270 | 134–423 | 183–651 | 204–944 |
| 7 |  |  |  |  |  | 205–540 | 219–1031 | 252–1713 | 292–2826 |
| 8 |  |  |  |  |  |  | 282–1870 | 329–3583 | 343–6090 |
| 9 |  |  |  |  |  |  |  | 565–6588 | 581–12677 |
| 10 |  |  |  |  |  |  |  |  | 798–23556 |

Dokładnie znane: 18 z 45 par (9 trywialnych z s = 2, (3,3)…(3,9) i (4,4), (4,5)). Otwartych: 27 par. Nowsze od przeglądu: R(6,8) ≥ 135 i R(8,10) ≥ 345 (arXiv:2610.12122). Grafy na granicy są w repo tylko dla rodzin z części 2.

## 2. Panel miar (rodziny z grafami na granicy; próbka do 150 grafów)

| rodzina | R | grafy w repo | stopnie | symetryczne | r | r losowe | odstęp od chaosu | ostrość (ostatnie 10%) | łańcuch (nadwyżka) | luka zegara | ładunek |
|---|---|---|---|---|---|---|---|---|---|---|---|
| (3,3) | 6 | C5 | 2–2 | 1.0 | 0.333 | 0.333 | -0.0 | None | None | 0 | 0 |
| (3,4) | 9 | 3 grafy | 2–3 | 1.0 | 0.147 | 0.457 | 0.31 | 0.93 | 1.0 | 0 | 1 |
| (3,5) | 14 | 1 graf | 4–4 | 1.0 | 0.011 | 0.496 | 0.485 | 0.45 | 1.0 | 0 | 0 |
| (3,6) | 18 | 7 (pełny) | 4–5 | 0.86 | 0.371 | 0.537 | 0.166 | 0.5 | 0.71 | 1 | 2 |
| (3,7) | 23 | 191 (pełny) | 4–6 | 0.24 | 0.409 | 0.523 | 0.114 | 0.5 | 0.21 | 1 | 2 |
| (3,9) | 36 | 1 (pełny) | 8–8 | 1.0 | 0.0 | 0.515 | 0.515 | 0.58 | 0.01 | 0 | 1 |
| (4,4) | 18 | 1 (pełny) | 8–8 | 1.0 | 0.333 | 0.507 | 0.174 | -1.16 | 1.0 | 0 | 0 |
| (4,5) | 25 | 352 366 (pełny) | 7–13 | 0.02 | 0.48 | 0.532 | 0.052 | 0.82 | 0.78 | 0 | 7 |
| (4,6) | 36–40 | 37 (niepełny) | 11–16 | 0.43 | 0.491 | 0.535 | 0.045 | 0.79 | 0.01 | ≥2 | 3–7 |
| (5,5) | 43–46 | 656 (niepełny?) | 19–22 | 0.39 | 0.453 | 0.524 | 0.071 | 0.94 | 0.43 | 1 | 4–7 |

(2,t): graf na granicy to K_{t−1} cały niebieski, a widmo jest całkowicie zdegenerowane. To trywialny „idealny porządek”.
(3,3) C5: za mało wartości własnych, by r coś znaczyło.

## 3. Analiza hipotez (walidacja „ukryj jedną rodzinę i przewiduj”)
**Powtarzalność ostrości (5 losowań):** (3,7) 0,38 ± 0,13; (4,5) 0,62 ± 0,18; (5,5) 0,92 ± 0,12.
Kolejność (3,7) < (4,5) < (5,5) się utrzymuje, ale miara jest szumna. Pojedyncze wartości z wcześniejszej tabeli (0,36 / 0,56 / 0,79) mieszczą się w tym rozrzucie.
**Czy miary widma przewidują wartość R?** Regresja R ≈ a·miara + b na 7 rozwiązanych rodzinach, test „ukryj jedną”:
| miara | korelacja z R | średni błąd przewidywania R |
|---|---|---|
| odstęp od chaosu | +0,09 | 11,7 |
| ostrość | −0,24 | 11,7 |
| udział symetrycznych | −0,26 | 8,0 |
Wszystkie zawodzą: korelacja jest bliska 0, a „przewidywania” dla (4,6) i (5,5) wynoszą ok. 17–22, czyli mniej niż znane dolne granice.
Odniesienie R ≈ c·C(s+t−2, s−1) ma błąd 1,8 na rodzinach małych, ale dla (5,5) daje ok. 59, ponad udowodnioną granicę 46. Ekstrapolacja zawodzi.
**Wniosek:** prawo widma (porządek przy granicy, kruchość, skok fazowy) jest prawdziwą cechą grafów ekstremalnych, ale **nie koduje wartości R**.
Pomysł „termometru” (odczytanie R z ostrości) obalam na obecnych danych. Ostrość rośnie z R tylko jakościowo i z dużym szumem.
Odstęp od chaosu zależy głównie od tego, czy na granicy leży cyrkulant: (3,5), (3,9) i (3,4) mają wysoki odstęp, bo mają luka 0 i mało grafów.

## 4. Model „włókien”: liczba grafów na granicy a siła porządku
Pomysł M. Machury: mało grafów na granicy daje ciasny splot (silny porządek), dużo grafów daje luźną linę z wielu cienkich włókien.
Dane (N = liczba grafów na granicy, porządek = odstęp od chaosu):
(3,5) 1: 0,485 · (3,9) 1: 0,515 · (4,4) 1: 0,174 · (3,4) 3: 0,31 · (3,6) 7: 0,166 · (3,7) 191: 0,114 · (4,5) 352 366: 0,052 · (4,6) ≥ 37: 0,045 · (5,5) ≥ 656: 0,071
Korelacja Spearmana N z porządkiem: **−0,85 (p = 0,004)**. Im więcej włókien, tym słabszy splot.
Dopasowanie na 7 rodzinach rozwiązanych: porządek ≈ 0,340 − 0,062·log10 N.
**Hipoteza H4 (prowokacyjna, słaba):** z tego wzoru zmierzony porządek (5,5) odpowiada N ≈ 23 000 grafom, a nie 656. Dla (4,6) daje N ≈ 61 000, a znanych jest 37.
Jeśli model jest trafny, oba katalogi byłyby niepełne. Dla (4,6) jest to zgodne z wiedzą, bo katalog „some” jest uznany za niepełny. Dla (5,5) przeczyłoby to przypuszczeniu McKaya–Radziszowskiego.
Zastrzeżenia: tylko 7 punktów, duży szum miary (±0,1), mieszanie się efektu cyrkulantów i rozmiaru n. Nowe grafy musiałyby też być dalekie od znanych (Lieby–McKay: brak wspólnych 37 wierzchołków). Traktować jako trop do sprawdzenia, nie wniosek.

### Poprawka modelu włókien: drobna zmiana usuwa H4 dla (5,5)
Do modelu dodajemy jedną cechę: czy na granicy istnieje idealny zegar (luka zegara 0 albo 1). Błąd „ukryj jedną”:
| model | błąd | (5,5): N zgodne ze zmierzonym porządkiem | (4,6): N zgodne |
|---|---|---|---|
| porządek ~ log N | 0,180 | 23 227 | 61 383 |
| **porządek ~ log N + zegar na granicy** | **0,106** (najlepszy) | **550** (znanych: 656) | 1 528 (znanych: 37) |
| porządek ~ log N + udział symetrycznych | 0,260 | absurdalnie dużo | absurdalnie dużo |
| tylko symetryczne / tylko zegar | 0,123 / 0,154 | – | – |
W lepszym modelu katalog 656 grafów (5,5,42) jest **zgodny** z pełnością, bo przewiduje ok. 550. Hipoteza H4 dla (5,5) upada.
Dla (4,6) model dalej wskazuje na więcej grafów, niż znamy, co zgadza się z uznaną niepełnością tamtego katalogu.
Wcześniejsza sprzeczność brała się z pominięcia efektu idealnego zegara: rodziny (3,5), (3,9), (4,4), (3,4) mają cyrkulant na granicy i przez to zawyżony porządek. Zastrzeżenie: 7 punktów i 3 parametry, więc ryzyko przeuczenia.

### Przewidywania zapisane PRZED pomiarem rodziny (3,8), n = 27 (R = 28, luka zegara 1, więc „zegar” = 0)
- Model 1: porządek = 0,340 − 0,062·log10 N
- Model 2: porządek = 0,232 − 0,059·log10 N + 0,146·[zegar na granicy]
| N grafów (3,8,27) | model 1 | model 2 |
|---|---|---|
| 10³ | 0,154 | 0,056 |
| 10⁴ | 0,092 | −0,003 |
| 10⁵ | 0,030 | −0,061 |
| 5·10⁵ | −0,013 | −0,102 |
Model 2 daje ujemny porządek przy dużym N, czyli wartość niemożliwą (minimum to około 0). Jeśli rodzina (3,8,27) okaże się liczna, model 2 przegra.
Brakuje pliku z grafami (3,8,27) (strona McKaya: users.cecs.anu.edu.au/~bdm/data/ramsey.html). Na PC jest tylko r36_16.g6.gz.

### Dodatkowy punkt: pełna rodzina (3,6,16) z PC (2576 grafów, poprawne)
r = 0,439, losowe 0,528, odstęp 0,089 (próbka z wyżarzania dawała 0,058). Punkt n = R − 2 krzywej ściskania (3,6).

### WYNIK TESTU (3,8), n = 27: pełny katalog 477 142 grafów (plik od M. Machury, sprawdzone 100 grafów: poprawne)
Zmierzony porządek: r = 0,476, losowe 0,513, **odstęp 0,037** (próbka 400). Symetryczne: 1%.
- Model 1 przewidywał −0,012, błąd 0,049.
- Model 2 przewidywał −0,103, błąd 0,140. **Model 2 obalony.**
- Model 1 jest lepszy, ale też chybia: postać liniowa w log N daje wartości ujemne przy dużym N.
**Nowy model (potęgowy, 8 rodzin rozwiązanych):** porządek ≈ 10^(−0,625) · N^(−0,145) · 10^(0,169·[zegar na granicy]). Błąd „ukryj jedną” wynosi 0,087 (najlepszy z dotychczasowych). Model nie daje wartości ujemnych.
Z niego zmierzony porządek (5,5) = 0,071 odpowiada N ≈ 4 000 grafów (znamy 656), a (4,6) = 0,045 odpowiada N ≈ 92 000 (znamy 37).
Niepewność jest bardzo duża: N ∝ porządek^(−6,9), więc ±0,02 w porządku daje N od około 700 do 39 000. Liczba 656 leży na brzegu tego przedziału.
Wniosek: dane nie rozstrzygają pełności katalogu (5,5). Hipoteza H4 jest słabo żywa, nie potwierdzona i nie obalona.

### Dwie „podgrupy” jak kryształy i stopy (analogia M. Machury z metalami)
- „Kryształy”, czyli dokładny zegar na granicy (luka 0): (3,4) 0,31; (3,5) 0,485; (3,9) 0,515; (4,4) 0,174; (4,5) 0,052 (352 366 grafów, prawie same rozmyte).
- „Stopy”, czyli bez zegara na granicy (luka 1): (3,6) N = 7: 0,166 · (3,7) N = 191: 0,114 · (3,8) N = 477 142: 0,037. Spadek jest monotoniczny w N.
- Dopasowanie potęgowe tylko na „stopach” s = 3: porządek ≈ 10^(−0,665) · N^(−0,135). Dla (5,5), też „stop” (luka 1), zmierzone 0,071 odpowiada N ≈ 3 800. To ta sama skala co w modelu na wszystkich rodzinach.

### Czy (5,5) leży „pomiędzy” kryształami a stopami? (pytanie M. Machury)
Skala ciągła: 0 = stop, 1 = kryształ, według modelu potęgowego. Liczba grafów jak w katalogu:
- (5,5), N = 656: zmierzone 0,071. Stop z tym N dałby 0,090, kryształ 0,137. Położenie **−0,68**, czyli poniżej stopów, a nie pomiędzy.
- (4,6), N = 37: zmierzone 0,045. Stop dałby 0,133, kryształ 0,207. Położenie −2,93.
Pod względem budowy (5,5) wygląda na „pomiędzy”: zegar istnieje do 41 (luka tylko 1), 39% grafów ma symetrię, a zgodność z zegarem wynosi ok. 90%.
Widmowo jest jednak bardziej chaotyczna niż stop z 656 grafami. Napięcie da się wyjaśnić tylko na dwa sposoby: (a) grafów jest więcej niż 656 (H4), albo (b) (5,5) to trzeci typ, którego model nie opisuje.
