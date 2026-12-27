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
