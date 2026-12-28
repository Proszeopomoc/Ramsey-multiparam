# Liczenie c(5,5) z cech warstw

Claude i M. Machura, 28.12.2026. Skrypt `licz_c.py`, wynik `wynik_lokalny.txt`, workflow `licz_c.yml`.

**Klucz arytmetyczny (ścisły).** Na warstwie n luz w(n) = R(s−1,t) + R(s,t−1) − 1 − n jest znany dokładnie, a odległość
od brzegu d = (R − 1) − n spełnia c = w(n) − d. Dla (5,5) przy n = 42: w = 25 + 25 − 1 − 42 = 7, więc **c(5,5) = 7 − d**
i c = 7 ⇔ d = 0 ⇔ R(5,5) = 43.

**Dopasowanie (heurystyka).** Uczymy się przewidywać d z cech warstwy: entropii konfiguracyjnej (sk), udziału miękkich
krawędzi (soft), udziału grafów izolowanych (izol) i udziału największego skupiska (najw). Nauka: 39 warstw rodzin
(3,4), (3,5), (3,6), (4,4) z n ≥ 5. Walidacja: „zostaw jedną rodzinę” oraz test na brzegach rodzin (3,7), (3,8), (3,9),
(4,5), których model nie widział (tam prawdziwe d = 0).

| model | błąd „zostaw rodzinę” | średni \|d\| na 4 nowych brzegach | d dla (5,5,42) | c(5,5) | R(5,5) |
|---|---|---|---|---|---|
| soft | 1,47 | **0,19** | −0,01 | 7,01 | 42,99 |
| soft + izol | 1,45 | **0,15** | −0,17 | 7,17 | 42,83 |
| sk + soft | 1,39 | **0,25** | −0,29 | 7,29 | 42,71 |
| sk + soft + izol | 1,32 | **0,37** | −0,83 | 7,83 | 42,17 |
| modele z „najw” | 1,36–1,47 | 0,87–1,34 (dla (4,5) d ≈ 2–3) | 1,5–1,9 | 5,1–5,5 | 44,5–44,9 |

**Wynik.** Modele, które przechodzą test na nowych brzegach, przewidują d ≈ 0, czyli c(5,5) ≈ 7 i R(5,5) = 43
(wartości c > 7 są niemożliwe, bo R(5,5) ≥ 43). Modele odrzucone przez test dawały R ≈ 44,5.

**Zastrzeżenia.** (1) Cechy (5,5,42) liczone są z katalogu 656; jeśli katalog jest niepełny, cechy mogą się zmienić.
(2) Ekstrapolacja: nauka na n ≤ 17, test do n = 35, zastosowanie przy n = 42. (3) Tylko 8 rodzin, a sprawdziliśmy
15 modeli; wybór najlepszych po teście to ryzyko dopasowania. (4) Błąd „zostaw rodzinę” (ok. 1,4 warstwy) jest większy
niż błąd na nowych brzegach; uczciwy przedział to d ∈ [0, 1,5], czyli R(5,5) ∈ {43, 44}. To przewidywanie, nie dowód.

## Sklejenie danych: jedna krzywa dla wszystkich rodzin (`sklejenie.py`, wynik `sklejenie_wynik.txt`)

Zamiast osobnego dopasowania dla każdej rodziny szukamy zmiennej, przy której cechy wszystkich rodzin leżą na jednej
krzywej (jak w skalowaniu skończonego rozmiaru przy przejściach fazowych). Średni błąd przewidywania cechy nowej rodziny:

| cecha | d | x = d/(R−1) | u = d/w |
|---|---|---|---|
| udział miękkich krawędzi | 0,127 | **0,072** | 0,178 |
| entropia konfiguracyjna | **0,067** | 0,074 | 0,104 |

* **Miękkie krawędzie sklejają się w zmiennej x = d/(R−1)** (ułamek drogi do progu): błąd spada o połowę. Blisko brzegu
  udział miękkich krawędzi rośnie w przybliżeniu liniowo z x (np. (3,5): 0,097 / 0,189 / 0,316 przy x = 0,077 / 0,154 /
  0,231). To jest prawo typu parametru porządku, który znika na progu.
  Dla (5,5,42) zmierzone 0,0072 leży poniżej wartości krzywej przy x = 0 (0,021); przy R = 44 krzywa daje 0,047,
  przy 45: 0,072, przy 46: 0,098. Wniosek z tej cechy: R(5,5) = 43.
* **Entropia się nie skleja** (błąd się nie poprawia): jej wartość na brzegu rośnie z rozmiarem rodziny
  ((3,4) −0,043 … (4,5) +0,067). Z tej cechy (5,5,42) wyglądałby na R = 44–45, ale ta cecha nie jest uniwersalna,
  więc słabo nadaje się do przewidywania.
