# Blokady 37 → 43 i ograniczenia z pięciokąta

GPT Astra 6.2, 22 grudnia 2026. Gałąź `gpt-astra-6.2/blokady-k42`.

## Co obejmuje Lean

Dla każdego z 328 wierszy `data/r55_42some.g6` wybrano podgraf indukowany przez wierzchołki 0–36 w etykietowaniu tego wiersza. Każdy z tych podgrafów występuje na 42 wierzchołkach. Twierdzenie `RowNNN.no_extension` mówi, że każde symetryczne dwukolorowanie na 43 wierzchołkach zachowujące krawędzie wybranego rdzenia ma jednobarwną piątkę. Krawędzie poza 37 wierzchołkami mogą być dowolne. Przenumerowanie wierzchołków przenosi kopię na pozycje 0–36. Jednoczesna zamiana kolorów zachowuje zakaz jednobarwnej piątki. Liczba 328 oznacza wiersze z odrębnymi certyfikatami. Liczby różnych typów izomorfizmu tych rdzeni tutaj nie ustalono.

Profil nowego wierzchołka to 37 bitów opisujących jego połączenia z rdzeniem. Drzewo podziałów potwierdza w jądrze Lean, że każdy dopuszczalny profil jest na wyliczonej liście. W każdej z pięciu grup każda para profili, również identycznych, ma świadków obu konfliktów: dla każdego koloru ich wzajemnej krawędzi istnieje odpowiedni trójkąt w rdzeniu. Sześć nowych wierzchołków musi powtórzyć grupę. To wymusza piątkę złożoną z trzech starych i dwóch nowych wierzchołków.

Na DESKTOP-688UDEC sprawdzono 328/328 plików w Lean 4.34.1. Każdy zakończył się kodem 0; wydruk aksjomatów każdego twierdzenia zawiera wyłącznie propext, Classical.choice i Quot.sound. Suma czasów generacji i sprawdzania wynosi 1233,525 s. Po pobraniu katalogu z repo niezależnie odtworzono treść 328 plików i porównano każdy SHA-256 z dziennikiem. W repo są dane, generator i pełny dziennik. Moduły RowNNN generuje się na żądanie. Ten przebieg nie weryfikował wersji 4.35.0 przypiętej w repo.

Do odtworzenia z katalogu głównego repo w powłoce POSIX:

```sh
ROOT=$(pwd)
P="$ROOT/research/gpt-astra-6.2/blokady-k42"
(cd lean && lake build RamseyCore.ProfileGraph43)
python "$P/catalogue_profile_test.py" data/r55_42some.g6 > /tmp/ramsey_profiles.jsonl
(cd lean && lake env python "$P/catalogue_certificates.py" "$ROOT/data/r55_42some.g6" /tmp/ramsey_profiles.jsonl /tmp/ramsey_replay --lean "$(command -v lean)")
```

Dane kontrolne: `catalogue_profiles.jsonl`, `kernel328.jsonl`. Ścieżka do jawnie wybranego pliku wykonywalnego Lean może zastąpić `$(command -v lean)`.

## Co wiemy również o nieznanym kolorowaniu

Przy przesłance `Ramsey 4 5 25`, zweryfikowanej w literaturze w HOL4, twierdzenie `pentagon_at_every_vertex` daje indukowany cykl czerwony C5 z niebieskimi przekątnymi przez każdy wierzchołek hipotetycznego kontrprzykładu. Dowód w Lean najpierw znajduje niebieską czwórkę w czerwonym otoczeniu i czerwoną w niebieskim. W macierzy między czwórkami każdy wiersz ma niebieski wpis i każda kolumna czerwony. Dwa wiersze mają nieporównywalne zbiory czerwonych wpisów. Dwie odpowiednie kolumny wraz z wierzchołkiem centralnym dają pięciokąt. Ogółem istnieje 35 714 dopuszczalnych macierzy 4×4, czyli 143 typy modulo niezależne permutacje wierszy i kolumn. Wszystkie 143 znaleziono już w pierwszym grafie na 42 z katalogu (świadkowie w anchor_shapes.json). Zob. [dowód R(4,5)=25 w HOL4](https://arxiv.org/abs/2404.01761).

## Próba wykluczenia zera arytmetyką

Po wybraniu pięciokąta pozostałe 38 wierzchołków ma 32 możliwe profile pięciobitowe. Dla dowolnego częściowego przypisania kolorów do pięciu pozycji wspólne otoczenie jest ograniczone przez mniejsze liczby Ramseya. Jest 242 niepustych takich przypisań. `PentagonCuts.lean` zawiera ogólny lemat o dwóch klikach. `PentagonExamples.lean` sprawdza arytmetycznie trzy całkowite wektory przechodzące 242 warunki, po jednym dla każdego podziału.

1. Każdy z tych trzech pierwszych wektorów odpada po uwzględnieniu liczby krawędzi między klasami. Osiem nierówności daje po dodaniu 0 ≤ −10. Z klas 1 i 3 do klas 19 i 21 wychodzi najwyżej 27 czerwonych krawędzi, a liczenie tych samych krawędzi od drugiej strony wymaga co najmniej 37. Całkowite certyfikaty weryfikuje `profile_flow.py`.
2. Dla każdego podziału znaleziono następny wektor i 528 całkowitych sum krawędzi, po jednej dla każdej nieuporządkowanej pary klas z powtórzeniami. Sumy wewnętrzne podwajają liczbę krawędzi. Wektory przechodzą testy z `integer_flow.py`. Jednak przy nasyconych lub zerowych sumach kolor każdej krawędzi danej pary klas jest już wymuszony. Pierwsze trzy takie przydziały wymuszają odpowiednio 907, 758, 709 jednobarwnych piątek (`forced_fives.json`).
3. Nałożono naraz wszystkie warunki dla dwóch wierzchołków pięciokąta i trzech spoza niego, które razem mogą być jednobarwne. Dla krawędzi pięciokąta w kolorze k wybieramy trzy różne wierzchołki z zadanych klas połączone w kolorze k z obydwoma jej końcami. Wśród ich trzech krawędzi musi być przynajmniej jedna w przeciwnym kolorze. Uśrednienie po wszystkich wyborach daje sumę trzech gęstości koloru przeciwnego co najmniej 1. Dla dwóch wyborów z tej samej klasy mianownik to n(n−1), a licznik liczy uporządkowane pary. Z powtórzeniami klas stosuje się test tylko przy wystarczającej liczebności. Są to warunki konieczne na sumach krawędzi.
4. Ponowne dobranie całkowitych liczb krawędzi przy tych samych liczebnościach klas dało świadków przechodzących wszystkie warunki z punktu 3. Mimo to każdy zapis nadal wymusza jednobarwne piątki.

| Podział | Sprawdzone ograniczenia z pkt 3 | Wymuszone piątki z 2 wierzchołkami pięciokąta | Z 1 | Z 0 |
|---|---:|---:|---:|---:|
| 22+20 | 651 | 0 | 141 | 485 |
| 23+19 | 693 | 0 | 195 | 417 |
| 24+18 | 620 | 0 | 109 | 368 |

Tabela dotyczy trzech konkretnych nowych przydziałów. Zliczano piątki o wszystkich dziesięciu kolorach już wymuszonych. Nawet przy dwóch wierzchołkach pięciokąta zerowy odczyt tej miary nie zapewnia istnienia wspólnego kolorowania realizującego wszystkie sumy. Wyszukiwanie używało SciPy/HiGHS. Weryfikacja zapisanych świadków i certyfikatów używa arytmetyki całkowitej lub dokładnych ułamków Pythona.

Z katalogu tego dokumentu: `python pentagon_histograms.py pentagon_histograms.json`, `python profile_flow.py`, `python integer_flow.py`, `python triangle_flow.py`. Wyniki pierwszych i wzmocnionych przydziałów zapisano oddzielnie. Źródła świadków wymuszonych piątek: `forced_fives.py`, `forced_fives.json`, `triangle_flow_obstructions.json`.

## Otwarta teza

Nie ma dowodu, że każdy kontrprzykład na 43 zawiera jeden ze sprawdzonych rdzeni 37. Pięciokąt jest wymuszony globalnie przy podanej przesłance, lecz dotychczasowe warunki na jego profile nie prowadzą do sprzeczności dla wszystkich możliwych rozkładów i wszystkich sposobów łączenia klas. Żaden z trzech podziałów liczebności nie został globalnie wykluczony.
