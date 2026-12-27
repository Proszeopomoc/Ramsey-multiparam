# Kąty i ich sumy (27.12.2026): wynik negatywny
Wierzchołki leżą na sferze w 3D (trzy najsilniejsze wektory własne macierzy Seidela). Liczone są: kąty między wierzchołkami, sumy kątów z jednego wierzchołka i nadmiar sferyczny (suma kątów − 180°) trójkątów czerwonych, niebieskich i mieszanych.
Grafy (5,5,42) nr 1, 42 i 256, a obok każdego losowy graf o tych samych stopniach (`wynik.txt`).
Wszystkie miary grafów (5,5,42) mieszczą się w rozrzucie grafów losowych. Na przykład nadmiar czerwonych trójkątów wynosi 45,7–49,0° wobec 43,2–46,3° u losowych, a sumy kątów z wierzchołka różnią się o mniej niż jedno odchylenie standardowe.
To, że czerwone są „bliżej” (74° wobec 109°), wynika z samej konstrukcji zanurzenia i zachodzi też w grafach losowych.

## Kąty połączone z łańcuchem (zegarem) dokładnie (`zeg.c`, `wzor.py`, `fix.py`)
Wierzchołek i stoi pod kątem 360°·i/n, a kolor cięciwy zależy tylko od jej kąta. Pięć punktów dzieli okrąg na 5 łuków o sumie 360°.
K5 jest jednokolorowa, gdy wszystkie 10 kątów (sum kolejnych łuków) ma ten sam kolor.
| n | kąt jednostkowy | najmniej jednokolorowych K5 w najlepszym zegarze (wyżarzanie) | najwięcej przez jedną krawędź | poprawek potrzeba ≥ |
|---|---|---|---|---|
| 41 | 8,78° | 0 | – | 0 |
| 42 | 8,57° | 168 | 10 | 17 |
| 43 | 8,37° | **43** | 4 | 11 |
| 44 | 8,18° | 176 | 6 | 30 |
Przy 43 najlepszy znaleziony zegar (czerwone d = 1,2,3,6,8,9,10,12,14,17,21) psuje **jeden jedyny wzór kątowy**: pięć punktów w równych odstępach 3 (łuki 25,1°, 25,1°, 25,1°, 25,1°, 259,5°), czyli wszystkie jego obroty (43 kopie). Wszystkie cięciwy 3, 6, 9, 12 są czerwone.
Naprawa tego zegara: CaDiCaL, „najwyżej k zmienionych krawędzi i brak jednokolorowej K5”. k = 11: UNSAT (24 s). k = 14: UNSAT (153 s). Obu nie zweryfikowano DRAT.
Jest to wynik tylko dla tego jednego zegara, nie dla wszystkich grafów.

## Zegar dla każdego wierzchołka (`lanp.c`, `lok.py`, 60 grafów (5,5,42) i 20 losowych o tych samych stopniach)
Ułożenie na okręgu dobiera wyżarzanie. Zegar wierzchołka to jego rząd kolorów odczytany od jego miejsca: przesunięcie k = 1…41.
| miara | (5,5,42) | losowe |
|---|---|---|
| zgodność zegara wierzchołka z zegarem wspólnym | 0,821 | 0,734 |
| zgodność z sąsiadem na okręgu (synchronizacja) | 0,740 | 0,613 |
| wierzchołki z przesuniętą fazą (najlepiej pasują po przesunięciu) | 3% | 6% |
| „obcy” wierzchołki (zgodność < 0,65) na graf | 0: 38 grafów, 1: 10, 2: 5, 3: 6, 4: 1 | zwykle 2–7 |
- Zegary są zsynchronizowane. Fazy prawie nie dryfują: błąd nie polega na przesunięciu, tylko na pojedynczych krawędziach.
- Część grafów ma 1–4 „obce” wierzchołki o zegarze na poziomie losowym.
- Przykład: graf nr 19 ma jeden obcy wierzchołek (zgodność 0,51), a pozostałe 41 mają 0,78–1,00. Jeden wierzchołek ma zegar idealny (1,00).
- Na 43 wierzchołkach dokładny zegar ma każdy stopień parzysty (2|S|), więc wierzchołek „21 czerwonych + 21 niebieskich” w zegarze nie występuje.
