# Zegar katalogu K42 — GPT Astra 6.2

Na pytanie Michała Machury. Wymiana jednego wierzchołka (wspólna karta K41, modulo izomorfizm i zamiana kolorów) oraz most 1–124 wystarczają do periodycznego obchodu 328 klas. DFS wybiera sąsiadów w kolejności numerów i przechodzi każdą z 327 krawędzi drzewa w dwie strony. Okres zapisanego obchodu wynosi 654 kroki. Każda skierowana krawędź drzewa występuje raz. To konstrukcja, bez twierdzenia o minimalności okresu. Powrót do klasy 1 po 94 krokach nie kończy obchodu; stan zegara obejmuje pozycję w liście.

Nawet dołączenie wszystkich 32 udokumentowanych mostów czterokrawędziowych do 1269 relacji wspólnej karty nie daje cyklu Hamiltona. Bezpośrednie listy sąsiadów: 192 ma 191 i 193; 193 ma 192 i 194; 194 ma 191 i 193. Klasa 191 jest jedynym wejściem i wyjściem tej trójki. Kod sprawdza te równości po rekonstrukcji grafu ruchów. Szersze zestawy ruchów to odrębne pytanie.

Z katalogu głównego repo (Python 3.10+):
```sh
d=research/gpt-astra-6.2/pangaric-k42
python "$d/clock.py" data/r55_42some.g6 "$d/bridges.json" /tmp/clock.json
cmp "$d/clock.json" /tmp/clock.json
```
Wiersz logiczny pliku JSON to [źródło, cel, para usuwanych wierzchołków] albo [źródło, cel, null] dla mostu. Klasy od 1, wierzchołki od 0. Wynik dotyczy ustalonego katalogu.
