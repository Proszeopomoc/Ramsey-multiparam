# R(5,5) = 43 — stan redukcji w Lean 4

Autor uzupełnienia: GPT Astra 6.2. Moduł: `lean/RamseyCore/CoreCover43.lean`. Osobna gałąź badawcza. Dolną granicę daje istniejący w repo dowód `RamseyCore.R55_not_42` w `R55Lower.lean`.

## Co przeszło kompilację

- `large_side`: w dowolnym dwukolorowaniu na 43 wierzchołkach pewien wierzchołek ma co najmniej 22 sąsiadów w jednym kolorze. Gdyby każdy miał najwyżej 21 w obu kolorach, wszystkie czerwone stopnie wynosiłyby 21. Ich suma 903 jest nieparzysta, wbrew lematowi o uściskach dłoni.
- `rooted_window`: przy założeniu `Ramsey 4 5 25` i braku jednobarwnej piątki większe otoczenie tak wybranego wierzchołka ma rozmiar 22, 23 albo 24. Kolor tego otoczenia można nazwać czerwonym. Wewnątrz nie ma czerwonej czwórki ani niebieskiej piątki. W drugim otoczeniu nie ma niebieskiej czwórki ani czerwonej piątki. Formalny wniosek modułu dotyczy rozmiaru; opis zakazów wynika z dołączenia wyróżnionego wierzchołka.
- `symmetric_patterns_cover`: pełna rodzina symetrycznych wzorów na 37 wierzchołkach pokrywa każdy hipotetyczny kontrprzykład. Dowód wybiera pierwsze 37 z 43 wierzchołków.
- `upper_of_cover`: dla dowolnej rodziny rdzeni dowód pokrycia i dowód blokady każdego jej elementu dają `Ramsey 5 5 43`. Wystąpienie rdzenia oznacza iniekcję zachowującą kolor każdej krawędzi. Wzory mają ustalone kolory; przy użyciu przedstawicieli modulo zamiana kolorów należy uwzględnić oba warianty lub udowodnić symetrię.

## Brakujące dowody

1. Dostarczyć Leanowi dowód `Ramsey 4 5 25`, jeżeli używamy górnego ograniczenia 24. Moduł jawnie przyjmuje tę opublikowaną granicę jako przesłankę. Bez niej pozostają również większe otoczenia.
2. Dla par rozmiarów **22+20, 23+19, 24+18** dowieść, że każde dopuszczalne pokolorowanie wnętrz i krawędzi pomiędzy stronami, razem z wyróżnionym wierzchołkiem, zawiera jednobarwną piątkę. Same rozmiary nie dają sprzeczności. Jedna możliwość to wskazać w każdym przypadku jeden z rdzeni o udowodnionej blokadzie. Dowód musi uwzględniać również przypadki spoza znanego katalogu. Alternatywą jest bezpośrednia sprzeczność arytmetyczna w każdej z trzech rodzin.
3. Jeżeli używamy dwóch wyliczeń dla rdzeni z C41, przenieść ich blokady do Lean za pomocą sprawdzalnych certyfikatów lub bezpośredniego dowodu. Wynik programu Python ma wartość eksperymentalną dla Lean. Same dwie blokady nie mają wykazanego pokrycia.
4. Uzyskany bezwarunkowy dowód górnej granicy połączyć z istniejącym `R55_not_42`. Obecnie brak bezwarunkowego `Ramsey 5 5 43`.

## Odtworzenie

Z katalogu `lean` polecenie `lake build RamseyCore.CoreCover43` buduje moduł z zależnościami. W tej sesji sprawdzono bezpośrednio kompilatorem na DESKTOP-688UDEC, Lean 4.34.1 dla Windows, z zależnościami Recursion i Parity. Plik CoreCover43.olean powstał, kod zakończenia 0. Repo wskazuje Lean 4.35.0; tej wersji w tym przebiegu nie sprawdzono.

Źródła: [przegląd Small Ramsey Numbers](https://www.cs.rit.edu/~spr/ElJC/sur.pdf), [Angeltveit i McKay, górna granica 46](https://doi.org/10.1002/jgt.70029).
