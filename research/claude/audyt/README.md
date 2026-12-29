# Audyt entropii i „kwarc”: domeny oraz chiralność (Claude, 29.12.2026), przebieg Actions 52468522713

## 1. Sygnał „entropia ⇒ R(5,5) = 44–45” to błąd metody (`entropia_audyt.py`)

Krzywa s_k(x) z `licz_c/sklejenie.py` była uczona na (3,4), (3,5), (3,6), (4,4). Na brzegu dwie z nich to kryształy
(s_k < 0), dwie pośrednie; żadna nie jest szkłem. Ta sama metoda zastosowana na ślepo do brzegów o znanym R:

| rodzina | faza | prawdziwe R | z entropii | z miękkich krawędzi |
|---|---|---|---|---|
| (3,7) | szkło | 23 | 24 (+1) | 23 |
| (3,8) | szkło | 28 | 30 (+2) | 28 |
| (3,9) | kryształ | 36 | 37 (+1) | 36 |
| (4,5) | szkło | 25 | 27 (+2) | 25 |
| (5,5)* | szkło | ? | 45 | 43 |

Metoda entropii **zawyża R w każdym z czterech znanych przypadków** (o 1–2; dla szkieł średnio o 1,67), metoda miękkich
krawędzi trafia w 4/4. Odejmując zmierzone zawyżenie dla szkieł, entropia daje 45 − 1,67 ≈ 43,3. Przyczyna: krzywa nie
zna fazy szklistej, a szkła mają na brzegu s_k > 0 ((3,7) +0,032, (3,8) +0,054, (4,5) +0,067). Niepełność katalogu
(5,5) tylko podnosiłaby s_k (×1000 klas: 0,0221), czyli wskazanie entropii oddalałaby, a nie przybliżała do 43.
Wniosek: sygnał przeciw 43 nie jest informacją o (5,5), tylko znanym, zmierzonym obciążeniem metody.

## 2. Domeny polaryzacji i chiralność w (5,5,42) (`ferro.py`)

656 klas (328 + dopełnienia, wszystkie różne). Miękkich przełożeń 4080, żadne nie wychodzi poza katalog.
Skupiska (połączenia pojedynczymi przełożeniami): **12 = 6 par lustrzanych**, rozmiary 128, 96, 48, 40, 12, 4 (×2).

- **Każde skupisko to czysta domena**: wszystkie klasy mają ten sam znak współczynnika piezo d.
- **Bliźniak lustrzany Ḡ nigdy nie leży w skupisku G**: zawsze w skupisku-lustrze o przeciwnym znaku.
- |d| rośnie, gdy skupisko maleje: 0,036 (128), 0,033 (96), 0,040 (48), 0,043 (40), 0,044 (12), 0,047 (4).

Polaryzacja jest więc zachowana przez lokalną dynamikę: „skrętności” nie da się odwrócić drobnymi krokami, jak kwarcu
lewoskrętnego nie da się zamienić w prawoskrętny bez stopienia. (Skupiska liczone w obrębie znanego katalogu.)

## 3. „Kwarc w zegarku”: czy częstotliwość własna grafu wyznacza odległość od brzegu? (`rezonans.py`, przebieg 52470258251)

Cztery częstotliwości bezwymiarowe, kalibracja na 35 pełnych warstwach (3,4),(3,5),(3,6),(4,4), zmienna x = d/(R−1).

| częstotliwość | błąd zostaw-rodzinę / rozrzut | na ślepo: (3,7) | (3,8) | (3,9) | (4,5) | (5,5)* |
|---|---|---|---|---|---|---|
| sztywność λ2(L)/d̄ | 0.90 | +1 | +1 | trafione | trafione° | 43° |
| przerwa 1−λ2/λ1 | 1.06 | +2 | +2 | +3 | trafione° | 43° |
| Ramanujan | 1.22 | +1 | +1 | trafione | trafione° | 43° |
| rezonans piezo | 1.13 | trafione | trafione | brak | +6 | 43 |

° wartość poza zakresem krzywej kalibracji; odwrócenie wybiera wtedy najbliższy punkt, czyli sam brzeg — to „trafienie”
jest artefaktem, nie pomiarem.

Wynik negatywny: **żadna częstotliwość nie skleja rodzin** (błąd przewidywania dla nowej rodziny prawie równy całemu
rozrzutowi cechy), a testy na ślepo są niespójne. Wskazanie „43” dla (5,5) w trzech pierwszych wierszach wynika z wyjścia
poza zakres krzywej i nie jest poszlaką. Przyczyna: w kwarcu częstotliwość = stała materiałowa / grubość, a stała jest znana;
tu każda rodzina to inny „materiał” (inna gęstość krawędzi i stopnie), a stałej materiałowej nie umiemy wyznaczyć niezależnie.

## 4. „Tablica okresowa”: sztywność atomów (`atomy.py`, przebieg 52471114378)

Atom = sąsiedztwo wierzchołka w jednym kolorze; jest dobrym kolorowaniem niższej rodziny ((5,5) → atomy z (4,5)).
Sztywność atomu = udział par w sąsiedztwie, których przełożenie łamie reguły niższej rodziny (tylko wewnątrz atomu).

Kalibracja (300 grafów na warstwę): sztywność rośnie płynnie i monotonicznie do brzegu, np. (4,4): 0.118 (d=11) …
0.680 (d=2), 0.771 (d=1), 0.857 (brzeg). **Najlepsze sklejenie, jakie mamy: błąd zostaw-rodzinę 0.024 przy rozrzucie
0.234 (stosunek 0.10).** Brzegi uczące: (3,5) 0.857, (3,6) 0.815, (4,4) 0.857.

Test na ślepo:
- (3,7) 0.845, (3,8) 0.857, (3,9) 0.889: zgodne z wartościami brzegowymi, ale powyżej zakresu krzywej, więc odwrócenie
  nic nie mierzy (wybiera brzeg automatycznie).
- **(4,5) 0.734 → R = 27 zamiast 25 (błąd +2).** Jedyny pouczający test wypadł źle: atomy szkła (4,5) są na brzegu
  wyraźnie miększe niż atomy kryształów i rodzin (3,t).
- (5,5,42)* 0.810 → R = 44 według krzywej; wartość leży jednak między brzegiem (4,5) (0.734) a brzegami uczącymi
  (0.815–0.857), więc przy zmierzonym rozrzucie jest zgodna i z 43, i z 44.

Wniosek: sztywność atomów skleja rodziny (3,t) i (4,4) znakomicie, ale wartość na brzegu zależy od fazy (szkło (4,5) ma
miększe atomy), tak jak przy entropii. Bez krzywej dla szkieł odczyt dla (5,5) jest niewiarygodny. Ani poszlaka za 43,
ani przeciw.

## 5. Krzywa atomów dla szkieł (warstwy z usuwania wierzchołków), `usun.py`, przebieg 52472667287

Usuwanie k = 0..3 losowych wierzchołków z grafów brzegowych (próbka obciążona: tylko grafy rozszerzalne, jednakowo dla
wszystkich rodzin). Sztywność atomów:
(3,7) 0.846, 0.803, 0.756, 0.706; (3,8) 0.857, 0.824, 0.788, 0.750; (4,5) 0.734, 0.693, 0.652, 0.610;
(5,5)* 0.810, 0.791, 0.770, 0.749 (n = 42, 41, 40, 39).

Test zostaw-szkło (prawdziwe D0 = 0): (3,7) → 0 trafione, (3,8) → 0 trafione, **(4,5) → 3 (źle)**.
(5,5): błąd dopasowania R=43: 0.00001, 44: 0.00053, 45: 0.00203, 46: 0.00449 → **najlepsze R = 43**, wyraźnie.
Poszlaka umiarkowana: walidacja 2/3, a jedyny chybiony test to (4,5), najbliższy krewny (5,5) (atomy dwóch rodzajów).

## 6. Energia wiązania (wzór typu Weizsäckera), `wiazania.py`

c = defekt masy rekurencji: (3,3) 0, (3,4) 1, (3,5) 0, (3,6) 2, (3,7) 2, (3,8) 3, (3,9) 1, (4,4) 0, (4,5) 7.
Człon parzystości jest twierdzeniem (oba atomy parzyste ⇒ c ≥ 1: (3,4), (3,6), (4,5)). Żaden model (objętość,
powierzchnia, asymetria, parzystość, kombinacje) nie przewiduje lepiej niż średnia (błąd zostaw-jeden 1.54–2.41 wobec 1.53);
przewidywania c(5,5) rozrzucone od 0.4 do 13.7. **Wynik negatywny**: dziewięć znanych wartości to za mało i są zbyt
nieregularne (dominuje (4,5) z c = 7).

## 7. Kolorowania warstwowe („grafen”) dla (5,5) przez SAT, `warstwy_sat.py` (CaDiCaL), przebieg 52472667287

b warstw po m wierzchołków (Z_m obraca wszystkie warstwy naraz) + a wierzchołków szczytowych. Sprawdzone na znanych
przypadkach ((3,5) 13 jest / 14 brak; P17 jako 1×17 i 2×8+1; (5,5) 41 cykliczny jest).

| n | budowa | wynik |
|---|---|---|
| 42 | 2×21 | BRAK (UNSAT) |
| 42 | 1×41 + 1 | BRAK (UNSAT) |
| 42 | 2×20 + 2 | BRAK (UNSAT) |
| 43 | 1×42 + 1 | BRAK (UNSAT) |
| 43 | 2×21 + 1 | BRAK (UNSAT) |
| 43 | 3×14 + 1 | BRAK (UNSAT) |
| 42 | 3×14 | BRAK (UNSAT) |
| 42: 6×7, 7×6, 21×2; 43: 6×7+1, 7×6+1 | — | przerwane po limicie 340 min (nierozstrzygnięte) |

Zgodne z katalogiem (wszystkie znane grafy 42 mają |Aut| ≤ 2): żadna struktura warstwowa z symetrią rzędu ≥ 14 nie istnieje
ani na 42, ani na 43 wierzchołkach (dodatkowo 42 = 3×14 wykluczone). To niezależne od katalogu wykluczenia (dokładne, przez SAT).
Żaden przebieg nie dał grafu spoza katalogu. Struktury z warstwami po 2, 6 i 7 wierzchołków nie zmieściły się w limicie.

## 8. Ładunki lokalne i namagnesowanie (`magnes.py`, przebieg 52477217496)

Ładunek/spin wierzchołka q_v = (luz niebieski − luz czerwony)/2, luz = maksymalny dozwolony stopień − stopień
(R(s−1,t)−1 dla czerwieni, R(s,t−1)−1 dla niebieskiego). Namagnesowanie M = średnie q_v. Dla (k,k) liczone też dopełnienie.

| rodzina | faza | M | udział M>0 / M=0 / M<0 | rozrzut lokalnych q | zakres q |
|---|---|---|---|---|---|
| (3,5) | kryształ | 0 | 0 / 100 / 0 % | 0 | 0 |
| (4,4) | kryształ | 0 | 0 / 100 / 0 % | 0 | 0 |
| (3,6) | pośredni | +0.82 | 100 / 0 / 0 % | 0.36 | 0..+1 |
| (3,7) | szkło | +0.77 | 100 / 0 / 0 % | 0.39 | −1..+1 |
| (3,8) | szkło | +1.22 | 100 / 0 / 0 % | 0.46 | −1.5..+1.5 |
| (4,5) | szkło | +0.74 | 100 / 0 / 0 % | 0.66 | −3.5..+3.5 |
| (5,5)* | szkło | ±0.16 | 50 / 0 / 50 % | **0.88** | −1.5..+1.5 |

Zmierzone:
- Kryształy są niemagnetyczne: każdy wierzchołek ma q = 0 (zamrożenie przy zerowym ładunku wymusza regularność).
- Szkła poza przekątną są „ferromagnesami”: każdy graf ma ten sam znak M (przechył ku nasyceniu koloru zakazującego
  mniejszej kliki; asymetria s ≠ t działa jak pole zewnętrzne).
- (5,5,42) ma najsłabsze namagnesowanie netto i największe lokalne momenty: **obraz szkła spinowego** (zamrożone momenty,
  prawie zerowa suma). Dwa znaki po 50% wynikają z symetrii lustrzanej; M ≠ 0 jest wymuszone parzystością
  (C(42,2) = 861 nieparzyste, więc czerwonych krawędzi nie może być dokładnie połowa).
- **Polaryzacja piezo to w praktyce namagnesowanie**: korelacja 0.961, zgodność znaków 99.4%. Domeny z ferro.py są więc
  domenami magnetycznymi; liczba czerwonych krawędzi w katalogu: 423–438.
