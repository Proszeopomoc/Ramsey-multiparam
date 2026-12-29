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
