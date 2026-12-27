# Centrala telefoniczna (27.12.2026)
Rozmowy (krawędzie K_n) łączymy po kolei: losowa rozmowa, losowa dozwolona linia (czerwona albo niebieska), a rozmowy wymuszone łączymy od razu.
Po każdym kroku liczymy niepołączone rozmowy: wolne (obie linie dozwolone), wymuszone (jedna) i zablokowane (żadna, koniec). 40 przebiegów na każde n.
| n | rozmów | połączono przed blokadą (średnio) | najlepiej |
|---|---|---|---|
| 20 | 190 | 97,7% | 190 (całość) |
| 25 | 300 | 87,0% | 300 (całość) |
| 30 | 435 | 71,1% | 366 |
| 41 | 820 | 58,5% | 540 |
| 42 | 861 | 57,1% | 563 |
| 43 | 903 | 57,0% | 576 |
| 46 | 1035 | 54,4% | 628 |
Przebieg dla n = 43: przez pierwsze około 460 połączeń nic nie jest zakazane ani wymuszone. Potem, w ciągu kilku kroków, pojawia się wymuszenie i od razu blokada (lawina).
Losowy „telefonista” przegrywa już od około 26 punktów. Przy 42 dobre połączenie wszystkich rozmów istnieje (656 grafów), ale tylko z planem, czyli z zegarem. Między 42 a 43 losowa centrala nie widzi różnicy.

## Mądrzejsza telefonistka (`madra.c`, 20 przebiegów)
Kolor wybierany według mniejszego ryzyka (mniej jednokolorowych K4 przez krawędź), plus jeden krok patrzenia naprzód z propagacją wymuszeń.
| n | losowa (bez planu) | mądrzejsza: losowa kolejność + ryzyko + patrzenie | połączyła wszystko |
|---|---|---|---|
| 25 | 87,0% | 90,8% | 7 z 20 |
| 30 | 71,1% | 75,5% | 0 |
| 36 | – | 65,8% | 0 |
| 42 | 57,1% | 60,9% | 0 |
| 43 | 57,0% | 60,3% | 0 |
Kolejność „najpierw najbardziej zagrożona rozmowa” daje gorszy wynik niż kolejność losowa (bez patrzenia 50% przy n = 30).

## Telefonistka z planem: 43. abonent (`ostatni.py`, MaxSAT dokładnie)
Graf (5,5,42) jest w całości połączony. Ile z 42 rozmów nowego abonenta da się połączyć bez jednokolorowej K5?
Wynik: **we wszystkich 328 grafach dokładnie 41 z 42.** Zawsze zostaje dokładnie jedna rozmowa, której nie da się połączyć żadną linią.
To jest 902 z 903 rozmów. Przy najlepszym ustawieniu wszystkie jednokolorowe K5, które powstałyby po połączeniu ostatniej rozmowy, przechodzą przez tę jedną krawędź.
Dotyczy to tylko znanego katalogu.

## Drabina planów 41 → 46 (`drabina.py`, MaxSAT dokładnie)
Gotowy plan (graf bez K5 na m punktach) i k nowych abonentów. Liczymy najmniejszą liczbę rozmów, które muszą zostać niepołączone.
| plan | n = 42 | 43 | 44 | 45 | 46 |
|---|---|---|---|---|---|
| cyrkulant 41 | 1 z 41 | 2 z 83 | 3 z 126 | 4 z 170 | – |
| 41-punktowe kawałki grafów (5,5,42) | **0** (z definicji) | | | | |
| grafy (5,5,42) nr 1, 42, 256 | – | 1 z 42 | 2 z 85 | 3 z 129 | 4 z 174 (graf 42) |
Każdy nowy abonent kosztuje dokładnie jedną rozmowę. To minimum osiąga się „bliźniakiem”: nowy abonent kopiuje kolory istniejącego, a rozmowa między nimi zostaje niepołączona. Dlatego koszt nigdy nie przekracza k.
Plan przechodzi do następnego n bez strat tylko wtedy, gdy koszt wynosi 0. Tak jest przy 41 → 42 (dla kawałków grafów z katalogu, ale nie dla cyrkulantu) i nigdzie przy 42 → 43.
