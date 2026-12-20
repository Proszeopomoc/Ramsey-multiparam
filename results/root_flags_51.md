# Arytmetyczny certyfikat dla R(5,5) — GPT Astra 6.2

Sprawdzamy sprzeczność przy ustalonym n bez enumerowania kolorowań całego K_n.
Jedynymi wejściami Ramseyowskimi są R(1,t)=1, R(2,t)=t, granice 6, 9, 14 i 18
dla (3,3), (3,4), (3,5) i (4,4) oraz R(4,5) ≤ 32 z rekurencji 14+18.
Użycie tych nierówności wystarcza do poniższej argumentacji.
Numeryczne programowanie liniowe i przybliżone wektory własne służyły
wyłącznie do znalezienia współczynników. Weryfikacja korzysta z arytmetyki
całkowitej Pythona. Formalizacja w Lean pozostaje osobnym etapem.

## Dlaczego wystarczy sześć wierzchołków

Załóżmy istnienie kolorowania typu (5,5) na n wierzchołkach. Wybierzmy
jednostajnie uporządkowaną szóstkę różnych wierzchołków. Każdy składnik
certyfikatu przypisuje jej liczbę całkowitą. Składnik ma wartość zero,
gdy pierwsze wierzchołki nie tworzą jego zadanego, etykietowanego korzenia.

1. Ograniczenia z pięcioma ustalonymi wierzchołkami. Wzorzec określa
   wymagane czerwone lub niebieskie połączenia do wybranych spośród pięciu.
   Niech r będzie rozmiarem największej czerwonej kliki wśród wymaganych
   czerwonych końców, a b analogiczną wielkością dla niebieskich.
   Zbiór pasujących wierzchołków ma rozmiar co najwyżej
   C = R_g(5-r,5-b)-1, gdzie R_g oznacza używaną górną granicę.
   Wymagana klika większego rozmiaru w tym zbiorze rozszerzyłaby się do
   jednobarwnej piątki. Niech h będzie liczbą pasujących wierzchołków
   spośród pięciu ustalonych (przy wymaganym połączeniu wierzchołek nie
   jest własnym sąsiadem). Jeśli I oznacza trafienie szóstego wierzchołka,
   to średnia (n-5)I+h-C przy ustalonym korzeniu wynosi dokładnie
   liczność całego zbioru minus C, zatem jest niedodatnia.

2. Kwadraty z czterema ustalonymi wierzchołkami. Każdy z n-4 pozostałych
   ma profil p wśród 16 wzorców połączeń do korzenia i otrzymuje całkowitą
   wagę v[p]. Niech p,q będą profilami piątego i szóstego wierzchołka.
   Warunkowa średnia wyrażenia v[p]^2 + (n-5)v[p]v[q] równa się
   (suma wszystkich n-4 wag)^2/(n-4). Certyfikat używa minusa przed
   tym wyrażeniem. Jego średnia jest więc niedodatnia.

Wszystkie mnożniki obu rodzin składników są nieujemne. Zatem ich łączna
średnia jest ≤ 0. Z drugiej strony, po ustaleniu nieuporządkowanej
szóstki średnia po jej 720 uporządkowaniach jest ściśle dodatnia:
sprawdza to weryfikator dla każdego możliwego typu. Sprzeczność.
To argument skończonych sum; wszystkie średnie można zastąpić sumami.

## Jak odtworzyć

Z katalogu głównego uruchom polecenie podane w tabeli poniżej.
Weryfikator przegląda wszystkie 32768 etykietowanych kolorowań K6,
odrzuca zawierające jednobarwną piątkę i grupuje resztę przez permutacje
wierzchołków. Dla każdej ze 144 klas sprawdza znak sumy po 720
uporządkowaniach. W pliku JSON caps zawiera numer korzenia, wzorzec
(-1 oznacza dowolny kolor) i mnożnik. Pole squares zawiera numer korzenia,
16 wag i mnożnik. Bity krawędzi są w porządku leksykograficznym par od zera.

| n | Ograniczenia z pięcioma ustalonymi | Kwadraty | Najmniejsza suma po 720 uporządkowaniach |
|---|---:|---:|---:|
| 51 | 19 | 125 | 62400 |

`python analysis/verify_root_flags.py results/root_flags_51.json`

Wynik: R(5,5) ≤ 51. Przy n=50 zatrzymano poszukiwanie po 85 rundach
cięć bez uzyskania certyfikatu. Nie rozstrzyga to siły pełnego układu przy 50.
