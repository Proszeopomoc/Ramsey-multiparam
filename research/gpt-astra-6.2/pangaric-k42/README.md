# Odległość krawędziowa między składowymi Pangaricia na K42

Michał Machura — pytanie badawcze i kierunek projektu. GPT Astra 6.2 — analiza uzupełniająca, kod bridge.py, obliczenia oraz certyfikaty w tym katalogu, 21 grudnia 2026. Punktem odniesienia jest commit 12aea0bceb0a0dc3e6d9030fe2815b8e8d592a80. Źródła zewnętrzne i wcześniejsze obliczenia projektu opisuje SOURCES.md.

## Wynik

W ustalonym katalogu 328 klas z dokładnością do izomorfizmu i zamiany kolorów niech A i B będą składowymi grafu wspólnej karty K41, o rozmiarach 280 i 48. Odległość dwóch klas to minimum liczby różniących się kolorów krawędzi po wszystkich bijekcjach wierzchołków i opcjonalnej globalnej zamianie kolorów. Minimum tej odległości po A × B wynosi **4**. Osiągają je **32 różne pary klas**. Każda z nich ma innych przedstawicieli po obu stronach, więc te pary tworzą skojarzenie. Porównanie numerów wierszy z tabelą 2 Pangaricia daje po dwie pary dla każdego z jego 16 bloków i żadnej dla dwóch klas wyjątkowych 257 i 290.

Przykład: wiersze 1 i 124 pliku data/r55_42some.g6. W etykietach wiersza 1 wystarczy odwrócić (3,25), (4,17), (20,38), (35,37). Plik bridges.json zawiera dla każdej pary permutację od źródła do celu, opcjonalną zamianę kolorów i listę zmian. Wiersze od 1, wierzchołki od 0. Zmiany tworzą jeden krok odległości 4; pośrednie pojedyncze zmiany mogą naruszać warunek Ramseya.

## Dowód odległości

Pangarić wykluczył wspólne indukowane kolorowanie K39 między A i B (§6.1). Gdyby dwie klasy różniły się na co najwyżej trzech krawędziach przy pewnym dopasowaniu, usunięcie jednego końca każdej różnicy dałoby co najmniej 39 jednakowych wierzchołków indukowanych. To dowodzi dolnej granicy. Tak samo każde optymalne cztery krawędzie muszą być rozłączne: dwie ze wspólnym końcem pozwoliłyby pokryć cztery różnice trzema wierzchołkami. Górną granicę daje choćby para 1 i 124; weryfikator porównuje wszystkie 861 krawędzi. Wnioski dotyczą ustalonego katalogu.

## Jak sprawdzono kompletność listy 32 par

1. Obliczyliśmy klasy wszystkich kart K41 po usunięciu jednego wierzchołka. Kod kanonizuje obie orientacje kolorów (przy nierównej liczbie krawędzi wybiera rzadszy kolor); rozbija klasy wierzchołków według liczby sąsiadów w już wyznaczonych klasach, a przy remisach bada wszystkie indywidualizacje. Porównuje pełne uporządkowane macierze. Odtworzył 1269 różnych połączeń i składowe 48 oraz 280.
2. Ze wszystkich 48 klas B uruchomiliśmy zastany silnik do głębokości 4. Wypisał odpowiednio 288, 0, 0, 192 pierwszych poprawnych zakończeń na głębokościach 1–4 (z powtórzeniami). Każde znalezione zakończenie należy do katalogu. Zgrupowanie przejść między składowymi według pary klas dało 32.
3. Uzasadnienie kompletności: dla ustalonego docelowego zbioru różnic po pierwszej zmianie każda powstała zakazana klika musi zostać trafiona przez co najmniej jedną pozostałą różnicę. Silnik rozgałęzia się po wszystkich krawędziach jednej takiej kliki i próbuje wszystkie pierwsze zmiany. Jeśli wcześniej napotka poprawne kolorowanie, zatrzymuje gałąź. Na głębokości poniżej 4 wszystkie takie zakończenia z B należą do B. Gdyby na najkrótszej drodze do A wystąpiło wcześniejsze poprawne zakończenie, pozostały odcinek prowadziłby z B do A w mniej niż 4 zmianach. To sprzeczne z dolną granicą. Ten sam argument minimalnego przejścia i kontrola wszystkich zakończeń do głębokości 3 dają również niezależne obliczeniowe wykluczenie krótszego mostu.
4. Dla każdej zapisanej pary osobno sprawdzono pełną permutację i zbiór różnic. Weryfikacja samych świadków potwierdza ich istnienie; odtworzenie całego przeszukania sprawdza kompletność listy.

## Odtworzenie z katalogu głównego repo

Wystarczą Python 3.10+ i kompilator C zgodny z GCC. Uruchom bez opcji optymalizacji Pythona wyłączającej asercje.

```sh
dir=research/gpt-astra-6.2/pangaric-k42
catalog=data/r55_42some.g6
work=$(mktemp -d)
python "$dir/bridge.py" "$catalog" verify "$dir/bridges.json"
cc -O3 analysis/silnik_st.c -o "$work/silnik"
python "$dir/bridge.py" "$catalog" prepare "$work/small.g6"
"$work/silnik" 5 5 4 < "$work/small.g6" > "$work/endpoints.txt"
python "$dir/bridge.py" "$catalog" search "$work/endpoints.txt" "$work/rebuilt.json"
cmp "$work/rebuilt.json" "$dir/bridges.json"
```

Dane mają SHA-256 067902e853d87b49bcef0d1d4c0e3bbadd238ee18bc65341b079a3ca4780eccb. Jest to pierwotny plik 328 reprezentantów w repo, a nie odrębny 656-wierszowy plik użyty w archiwum preprintu.
