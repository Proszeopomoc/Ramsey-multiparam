# Obrót o 1° do 360° (Claude, 29.12.2026), `obrot.py`, przebieg Actions 52481829400

Jeden graf z każdej rodziny (pierwszy z pliku brzegowego). Rysunki: `obrot_laue.png`, `obrot_przeplyw.png`.

A. **Obracany kryształ**: wierzchołki na płaszczyźnie z dwóch modów własnych, detektor obracany co 0,5°, zliczane kierunki
krawędzi. Zajęte kierunki (z 360) / entropia kierunków: (3,5) 26 / 4.70; (4,4) 61 / 5.87; (3,9) 118 / 6.80; (3,6) 41 / 5.36;
(3,7) 61 / 5.91; (3,8) 80 / 6.25; (4,5) 111 / 6.74; (5,5)* 248 / 7.80 bitu. Kryształy (3,5) i (3,9) dają dyskretne
„refleksy”, szkła rozkład gęsty. (4,4) wypada niejasno, bo jego mod jest 8-krotnie zdegenerowany i wybór płaszczyzny jest
dowolny. Miara zależy też od liczby krawędzi, więc nie porównuje rodzin różnej wielkości.

B. **Obrót w przestrzeni kolorów** H(θ) = cos θ·A_cz − sin θ·A_nb: po 90° zamiana kolorów, po 180° zmiana znaku, po 360° powrót.
W kryształach wszystkie pary sąsiednich poziomów krzyżują się dokładnie (12/12, 16/16, 34/34); we wszystkich szkłach i w (3,6)
żadna (0 z 16 … 0 z 41): poziomy się omijają. Wspólne punkty przecięcia przy 135° i 315° są trywialne (tam H ∝ J − I).
Przyczyna: dla grafu regularnego A_cz i A_nb komutują, więc poziomy biegną po sinusoidach niezależnie; nieregularność sprzęga je.

Wniosek: obie sondy obrotowe odtwarzają podział kryształ/szkło (symetria i regularność), ale nie mówią nic nowego o R.
