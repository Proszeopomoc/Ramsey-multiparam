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
