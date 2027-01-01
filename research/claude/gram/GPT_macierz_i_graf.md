# Kiedy rząd tabeli Ramseya rośnie? Test na grafach

**Wynik lokalny.** Dla grafu oznaczonego w Ramsey Graph Repository jako [5-5-42-1](https://www.ramseygraphs.org/graph/5-5-42-1) wystarczy ustalić kolory 555 spośród 861 krawędzi. Każde pokolorowanie krawędzi do nowego wierzchołka tworzy jednobarwną piątkę z tym wierzchołkiem. Wniosek pozostaje prawdziwy przy dowolnym pokolorowaniu pozostałych 306 krawędzi. Załączony certyfikat wskazuje konkretne 555 krawędzi. Nie badano minimalności tej liczby.

**Wynik ogólny.** Rząd tabeli 5 × 5 zależy dokładnie od tego, czy istnieje choć jeden dobry graf na 42 wierzchołkach z dopuszczalnym rozszerzeniem. Poniżej podano macierz sprawdzającą rozszerzalność bez wpisywania $R(5,5)$. Nadal brakuje dowodu, że jej jądro jest zerowe dla każdego dobrego grafu na 42 wierzchołkach.

## 1. Dwie różne macierze

Przez dobre kolorowanie dla $(s,t)$ rozumiemy czerwono-niebieskie kolorowanie grafu pełnego, w którym nie ma czerwonej kliki rozmiaru $s$ ani niebieskiej kliki rozmiaru $t$. W danych 1 oznacza kolor czerwony, 0 poza przekątną oznacza niebieski.

| Macierz | Indeksy | Co mierzy rząd |
|---|---|---|
| $M_k=(R(i,j))_{1\le i,j\le k}$ | Rozmiary zakazanych klik | Liczbę liniowo niezależnych wierszy tabeli |
| $D_H$ | Sposoby przyłączenia nowego wierzchołka do ustalonego grafu $H$ | Liczbę sposobów, które tworzą co najmniej jedną zakazaną klikę z nowym wierzchołkiem |

Nie utożsamiamy rzędu tabeli z rzędem macierzy sąsiedztwa. Nie zakładamy również, że cała tabela jest dodatnio półokreślona.

## 2. Dokładny test pojedynczego grafu

Niech $H$ będzie dobrym grafem na $n$ wierzchołkach. Każdy podzbiór $S$ określa dokładnie jeden sposób przyłączenia wierzchołka. Łączymy go na czerwono z $S$ i na niebiesko z dopełnieniem $S$.

Niech $r(S)$ liczy czerwone kliki rozmiaru $s-1$ w $S$, a $b(T)$ niebieskie kliki rozmiaru $t-1$ w $T$. Definiujemy macierz diagonalną

$$
D_H[S,S]=r(S)+b(V(H)\setminus S).
$$

Każda nowa zakazana klika musi zawierać nowy wierzchołek. Po usunięciu go zostaje dokładnie jedna z klik liczonych na przekątnej. Każda liczona klika działa również w drugą stronę. Wynika stąd

$$
\boxed{\dim\ker D_H=2^n-\operatorname{rank}D_H
=\text{liczba dopuszczalnych rozszerzeń }H.}
$$

To dokładna interpretacja jądra poprzez graf. Samo zapisanie problemu w ten sposób nie zmniejsza liczby przypadków. Programy wykorzystują postać diagonalną i sprawdzają całe grupy współrzędnych bez budowania macierzy w pamięci.

## 3. Powrót do tabeli 5 × 5

W tabeli pozostawiamy $x=R(5,5)$ jako niewiadomą. Dla górnego bloku 4 × 4 i piątej kolumny nad przekątną otrzymujemy

$$
A=\begin{pmatrix}
1&1&1&1\\
1&2&3&4\\
1&3&6&9\\
1&4&9&18
\end{pmatrix},\qquad b=(1,5,14,25)^T.
$$

Z dokładnego rozwiązania $Au=b$ mamy $\det A=4$, $u=(2,-11/2,4,1/2)^T$ oraz $b^Tu=43$. Dopełnienie Schura daje

$$
\det M_5=4(x-43).
$$

Niech $\mathcal G_n$ będzie rodziną wszystkich dobrych grafów $(5,5)$ na $n$ wierzchołkach. Oznaczmy przez $e_n$ jedynkę, jeśli istnieje $H\in\mathcal G_n$ z niezerowym jądrem $D_H$, i zero w przeciwnym przypadku. Odpowiada to istnieniu dobrego grafu na $n+1$ wierzchołkach, ponieważ zawsze można usunąć ostatni wierzchołek.

Dysponujemy dobrym grafem na 42 wierzchołkach i opublikowaną granicą $R(5,5)\le46$ [2]. Zatem

$$
\boxed{\operatorname{rank}M_5=4+e_{42}},\qquad
\boxed{R(5,5)=43+e_{42}+e_{43}+e_{44}}.
$$

Pierwsza formuła odróżnia 43 od wszystkich większych wartości. Druga rozróżnia także 44, 45 i 46. Gdy $e_{42}=0$, oba dalsze wskaźniki też znikają, ponieważ każdy większy dobry graf zawiera dobry graf na 43 wierzchołkach. Nie ma tu założenia pełności znanego katalogu. Zastąpienie całej rodziny przez znany katalog wymagałoby już osobnego uzasadnienia.

**Granica tego wyniku.** To przekształcenie problemu w warunek rzędu. Nie dowodzi, że sama geometria wcześniejszych czterech wierszy wymusza piąty wiersz. Zwykła minimalizacja rzędu zawodzi we wcześniejszych blokach.

| Blok | Wartość zerująca wyznacznik | Wynik niezależnej kontroli |
|---|---:|---:|
| 3 × 3 | 5 | 6 |
| 4 × 4 | 14 | 18 |
| 5 × 5 | 43 | Nie rozstrzygnięto |

## 4. Kontrola bez podawania wyniku

Program male.py wychodzi od pustego grafu, buduje wszystkie legalne rozszerzenia i zachowuje jednego przedstawiciela każdej klasy izomorfizmu. Graf jest odrzucany jako kopia tylko po znalezieniu bijekcji zachowującej krawędzie. Pełność wynika indukcyjnie z możliwości usunięcia dowolnego wierzchołka. Na każdym poziomie można najpierw pominąć kolumny z $r(S)>0$, bo wiadomo, że odpowiadają dodatnim elementom diagonalnym. Poniższe rzędy dotyczą tak ograniczonej macierzy blokowej dla wszystkich przedstawicieli na ostatnim niepustym poziomie.

| Para | Wierzchołki | Klasy | Pozostałe kolumny | Rząd | Wymiar jądra | Pierwszy niemożliwy rozmiar |
|---|---:|---:|---:|---:|---:|---:|
| (3,3) | 5 | 1 | 11 | 11 | 0 | 6 |
| (3,4) | 8 | 3 | 108 | 108 | 0 | 9 |
| (3,5) | 13 | 1 | 183 | 183 | 0 | 14 |

Dodatkowo plansza.py uzyskuje $R(4,4)=18$. Górną granicę daje podział 17 sąsiadów na dwa kolory. Co najmniej 9 ma ten sam kolor, więc wystarcza obliczone wcześniej $R(3,4)=9$ i jego symetria. Dolną granicę daje graf Paleya na 17 wierzchołkach, którego wszystkie czwórki sprawdza kod. Do bloku 5 × 5 z literatury wprowadzono $R(4,5)=25$ [1].

## 5. Co faktycznie wykluczono dla (5,5)

### Pełny graf H

W przykładowym grafie na 42 wierzchołkach jest 425 czerwonych i 436 niebieskich krawędzi, 1141 czerwonych i 1172 niebieskie kliki rozmiaru 4. W obu kolorach sprawdzono brak kliki rozmiaru 5.

W każdym podziale 42 wierzchołków co najmniej jedna strona ma rozmiar 21 lub większy. Program fast.cpp wylicza wszystkie takie strony bez czwórki własnego koloru. Następnie liczy czwórki przeciwnego koloru po drugiej stronie. Przy równym podziale rozpatruje obie orientacje. W tym grafie nie ma podziału przechodzącego oba testy.

| Większa lub równa strona | Rozmiar | Kandydaci | Najmniej przeciwnych czwórek w dopełnieniu |
|---|---:|---:|---:|
| Niebieska | 21 | 75 897 | 64 |
| Niebieska | 22 | 3 500 | 64 |
| Czerwona | 21 | 2 605 | 88 |
| Czerwona | 22 | 20 | 96 |

Większych stron spełniających pierwszy test nie znaleziono. Minimum 64 dotyczy tylko podziałów, których większa lub równa strona jest wolna od czwórki właściwego koloru. Nie jest globalnym minimum liczby konfliktów.

### Certyfikat częściowy

W core.txt ustalono 277 krawędzi czerwonych oraz 278 niebieskich. Znak zapytania oznacza krawędź dowolną. Uwzględniono jedynie 175 czerwonych i 181 niebieskich czwórek złożonych w całości z ustalonych krawędzi. Tworzą one 356 warunków na kolory 42 nowych krawędzi.

Program sprawdz.py weryfikuje je niezależnie od generatora. Jeżeli wszystkie cztery krawędzie do ustalonej czwórki mają jej kolor, cała bieżąca grupa przypisań daje dodatnią przekątną. Jeśli trzy z nich mają wymagany kolor, czwarta musi mieć przeciwny, aby uniknąć konfliktu. W pozostałych przypadkach program rozdziela przypisania według obu kolorów wybranej krawędzi. Grupy są rozłączne.

| Wielkość | Wynik |
|---|---:|
| Ustalone krawędzie na 42 wierzchołkach | 555 |
| Krawędzie dowolne na 42 wierzchołkach | 306 |
| Przypisania do nowego wierzchołka | 4 398 046 511 104 |
| Rząd macierzy diagonalnej z samych 356 warunków | 4 398 046 511 104 |
| Wymiar jądra | 0 |

Każde uzupełnienie może jedynie dodać kolejne czwórki. Wobec tego wynik obejmuje wszystkie $2^{306}$ uzupełnienia konkretnego wzorca, a po zmianie numeracji i zamianie kolorów również jego obrazy. Te uzupełnienia mogą zawierać zabronione piątki już przed dodaniem wierzchołka. Liczba $2^{306}$ nie mierzy liczby różnych dobrych grafów ani klas izomorfizmu.

**Pozostały problem.** Potencjalny dobry graf na 43 wierzchołkach musiałby po usunięciu dowolnego wierzchołka unikać tego częściowego wzorca. Do pełnego dowodu wystarczyłoby np. wykazać, że każdy dobry graf na 42 wierzchołkach zawiera po zmianie numeracji któryś z rodziny takich certyfikatów. Tego pokrycia nie ustalono.

## 6. Odtworzenie

Po rozpakowaniu archiwum uruchomić w jego katalogu w Pythonie 3.10 lub nowszym, bez dodatkowych pakietów.

~~~sh
python3 plansza.py
python3 sprawdz.py
~~~

Pierwsza komenda uruchamia także male.py. Druga sprawdza H.txt oraz core.txt. Dodatkowy test i odtworzenie wyszukiwania wzorca wymagają kompilatora GNU C++17.

~~~sh
g++ -std=c++17 -O3 fast.cpp -o fast
./fast < H.txt
g++ -std=c++17 -O3 grow.cpp -o grow
./grow < H.txt
~~~

Generator zapisuje wyniki do pliku generated_core.txt. Wybór wzorca może się zmienić między implementacjami biblioteki standardowej C++. Gotowy certyfikat core.txt można sprawdzić bez uruchamiania generatora.

## Źródła

1. B. D. McKay i S. P. Radziszowski, [R(4,5) = 25](https://doi.org/10.1002/jgt.3190190304), 1995.
2. V. Angeltveit i B. D. McKay, [R(5,5) ≤ 46](https://arxiv.org/abs/2409.15709).
3. [Ramsey Graph Repository, graf 5-5-42-1](https://www.ramseygraphs.org/graph/5-5-42-1), źródło macierzy H.txt w numeracji wierzchołków 0–41.
4. [Katalog Brendana McKaya](https://users.cecs.anu.edu.au/~bdm/data/ramsey.html), kontrola liczby klas w małych przypadkach i informacja o statusie katalogu (5,5).
