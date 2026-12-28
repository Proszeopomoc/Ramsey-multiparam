# Spektroskopia brzegów (Claude, 29.12.2026), przebieg Actions 52408446252, `spektr.py`

Sondy na grafie brzegowym (n = R−1) i na kontroli: grafy losowe o tym samym ciągu stopni (3 na graf; rodziny > 2000 grafów: próbka 2000).

| rodzina | różne wartości własne / n | ⟨r⟩ | IPR·n | λ2/d̄ || kontrola: różne/n | ⟨r⟩ | IPR·n | λ2/d̄ |
|---|---|---|---|---|---|---|---|---|
| (3,4) | 0.750 | 0.435 | 1.66 | 0.478 || 0.889 | 0.495 | 1.86 | 0.329 |
| (3,5) | 0.308 | – | 2.03 | 0.656 || 1.000 | 0.500 | 2.07 | 0.365 |
| (3,6) | 0.916 | 0.457 | 2.08 | 0.552 || 1.000 | 0.539 | 2.16 | 0.372 |
| (3,7) | 0.974 | 0.441 | 2.33 | 0.558 || 1.000 | 0.530 | 2.37 | 0.410 |
| (3,8) | 1.000 | 0.493 | 2.36 | 0.573 || 1.000 | 0.531 | 2.45 | 0.432 |
| (3,9) | 0.229 | 0.435 | 2.32 | 0.627 || 1.000 | 0.599 | 2.65 | 0.444 |
| (4,4) | 0.176 | – | 2.43 | 0.805 || 1.000 | 0.567 | 2.25 | 0.626 |
| (4,5) | 0.999 | 0.469 | 2.40 | 0.668 || 1.000 | 0.529 | 2.41 | 0.608 |
| (4,6)* | 1.000 | 0.483 | 2.62 | 0.655 || 1.000 | 0.529 | 2.56 | 0.626 |
| (5,5)* | 1.000 | 0.462 | 2.17 | 0.699 || 1.000 | 0.529 | 2.62 | 0.722 |

⟨r⟩: średni stosunek sąsiednich odstępów poziomów; Poisson (niezależne poziomy) 0.386, GOE (chaos) 0.531.
IPR·n = 1 dla fali rozłożonej równo; więcej = bardziej skupiona. Przy zdegenerowanych wartościach (kryształy) IPR zależy od wyboru bazy.
Miękkie mody (λ < d̄/4) wyszły 0 wszędzie: przy tych n sonda „boson peak” nic nie widzi (pominięta w tabeli).

Zmierzone:
- Dyfrakcja: kryształy mają ostre, zdegenerowane widmo (0.18–0.31 różnych wartości na wierzchołek), szkła ciągłe — jak kontrola.
- **Statystyka poziomów: każde szkło brzegowe leży między Poissonem a GOE (0.44–0.49), kontrola przy tym samym n i stopniach
  daje 0.53.** Brzegi są „mniej chaotyczne” niż losowe grafy o tych samych stopniach: ukryty porządek, zgodny z wynikiem Ihary
  i z nadmiarem pięciokątów.
- (5,5,42): fale własne bardziej rozciągnięte niż w kontroli (IPR·n 2.17 vs 2.62); w innych szkłach różnica mała.
- Sztywność λ2/d̄ wiersza (3,t) wyraźnie większa niż kontrola; dla (5,5) nieco mniejsza.

## Ukryta symetria „jak w nadprzewodniku” (przełączanie Seidla), przebieg 52410070905, `ukryty.py`

Symetria cechowania grafu = przełączanie Seidla (odwrócenie kolorów między zbiorem wierzchołków a resztą).
Symetrie dwugrafu (klasy przełączeń) liczone jako |Aut(podwójnego nakrycia Seidla)|/2.

| rodzina | log2 Aut G | log2 Aut dwugrafu | Seidel różne/n | G ≅ dopełnienie | dwugraf ≅ odbicie |
|---|---|---|---|---|---|
| (3,4) | 3.00 | 4.19 | 0.625 | 0% | 33% |
| (3,5) | 5.70 | 5.70 | 0.308 | 0% | 0% |
| (3,6) | 1.14 | 1.14 | 0.916 | 0% | 0% |
| (3,7) | 0.34 | 0.34 | 0.974 | 0% | 0% |
| (3,8) | 0.01 | 0.01 | 0.999 | 0% | 0% |
| (3,9) | 7.71 | 7.71 | 0.229 | 0% | 0% |
| (4,4) | 7.09 | 7.09 | 0.176 | 100% | 100% |
| (4,5) | 0.04 | 0.04 | 0.999 | 0% | 0% |
| (4,6)* | 0.46 | 0.46 | 1.000 | 0% | 0% |
| (5,5)* | 0.35 | 0.35 | 1.000 | 0% | 0% |

Wynik negatywny dla hipotezy cechowania: w żadnym szkle przełączanie nie odsłania dodatkowej symetrii (dwugraf ma dokładnie tę
samą grupę), widmo Seidla jest ciągłe, a odbiciem samego siebie jest tylko kryształ P17 (4,4).
Porządek (5,5) **nie jest ukrytą symetrią** ani w zwykłym, ani w „cechowanym” sensie.

## Statystyka poziomów warstwa po warstwie, przebieg 52410260283, `warstwy.py`

Niedobór chaosu ⟨r⟩_graf − ⟨r⟩_kontrola: (3,5) −0.004, −0.035, −0.048, −0.064, −0.114 (od 5 do 1 przed brzegiem);
(3,6) −0.005, −0.001, −0.005, −0.031, −0.065, −0.111 (od 5 do brzegu); (4,4) −0.005 … −0.020 (słabo).
Niedobór pojawia się 2–3 wierzchołki przed brzegiem i rośnie płynnie: to mierzalny parametr porządku „przejścia szklistego”.
Na samym brzegu: (3,6) −0.111, (3,7) −0.089, (3,8) −0.038, (4,5) −0.060, (4,6)* −0.046, (5,5)* −0.067 — rozrzut zbyt duży,
by z wartości dla (5,5) odczytać odległość od brzegu.

## Ukryty podział na bloki i pryzmat, przebieg 52411391232, `bloki.py`

Defekt podziału równomiernego (0 = dokładna „komórka elementarna”), grupowanie spektralne na k bloków; pryzmat: udział
energii fluktuacji liczby trójkątów przy wierzchołku w ćwiartce modów o najwyższych i najniższych wartościach własnych A.

| rodzina | defekt k=2 | k=3 | k=4 | k=6 | pryzmat wysokie | niskie || kontrola k=2 | k=3 | k=4 | k=6 | wysokie | niskie |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (3,6) | 0.107 | 0.101 | 0.093 | 0.082 | 0.090 | 0.320 || 0.142 | 0.122 | 0.113 | 0.081 | 0.395 | 0.167 |
| (3,7) | 0.111 | 0.110 | 0.100 | 0.077 | 0.078 | 0.217 || 0.132 | 0.121 | 0.107 | 0.086 | 0.317 | 0.182 |
| (3,8) | 0.104 | 0.101 | 0.093 | 0.078 | 0.098 | 0.245 || 0.127 | 0.117 | 0.105 | 0.084 | 0.291 | 0.183 |
| (4,5) | 0.081 | 0.077 | 0.071 | 0.057 | 0.162 | 0.132 || 0.093 | 0.086 | 0.077 | 0.060 | 0.232 | 0.226 |
| (4,6)* | 0.071 | 0.067 | 0.063 | 0.052 | 0.018 | 0.079 || 0.086 | 0.079 | 0.070 | 0.058 | 0.264 | 0.211 |
| (5,5)* | 0.061 | 0.062 | 0.053 | 0.046 | 0.150 | 0.103 || 0.066 | 0.063 | 0.057 | 0.047 | 0.246 | 0.261 |

(kryształy: pryzmat nieokreślony, bo liczba trójkątów jest stała.)

Zmierzone:
- **Brak komórki elementarnej.** Defekt jest daleki od 0 i tylko nieco mniejszy niż w kontroli ((5,5) k=2: 0.061 vs 0.066;
  wiersz (3,t) 15–20% mniej). Ukryty podział na bloki nie wyjaśnia porządku.
- **Pryzmat.** W kontroli fluktuacje trójkątów leżą głównie na skrajach widma (sprzężone ze stopniem i z dużymi strukturami).
  Na brzegu przesuwają się: w wierszu (3,t) ku niskim wartościom własnym (wzór naprzemienny), a w (5,5) **w środek widma**
  (skraje 0.25 zamiast 0.51): lokalna gęstość trójkątów nie układa się ani w bloki, ani we wzór naprzemienny, jest „lokalna”.
  Zgodne z obrazem porządku krótkozasięgowego więzów.
