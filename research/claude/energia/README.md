# Dokładna energia dołożonego wierzchołka i oszacowanie wyżarzone (Claude, 29.12.2026), przebieg Actions 52533044512

## Energia (`progi.py`): czy da się dołożyć wierzchołek z co najwyżej k złymi klikami? (SAT, CaDiCaL, licznik kardynalności)
| rodzina, warstwa | grafów | dokładna energia (najmniejsza i rozkład) |
|---|---|---|
| **(5,5) n=42, katalog 328 klas** | 328 | **2: 2 klasy, 4: 1 klasa, > 4: 325**; żadna klasa nie ma energii 0, 1 ani 3 |
| (3,5) n=13 (kryształ) | 1 | 4 |
| (3,6) n=17 | 7 | 3: 1, 4: 6 |
| (3,7) n=22 | 191 | 2: 1, 3: 2, > 3: 188 |
| (3,8) n=27 | 3000 (próbka) | 3: 12, > 3: 2988 |
| (3,9) n=35 (kryształ) | 1 | 8 |
| (4,4) n=17 (P17) | 1 | 12 |
| (4,5) n=24 | 3000 (próbka z 352 366) | 3: 10, > 3: 2990 |
| (4,6)* n=35 | 37 | > 4 wszystkie |
Dopełnienie ma tę samą energię (zamiana kolorów zamienia S z jego dopełnieniem), więc wynik dla 328 klas obejmuje wszystkie 656.
Modele SAT przeliczane bezpośrednio; odpowiedzi UNSAT pochodzą z CaDiCaL i nie są (jeszcze) sprawdzone formalnie w Lean.

**Twierdzenie warunkowe.** Jeśli publiczny katalog (5,5,42) jest pełny, to każde 2-kolorowanie K43 ma co najmniej
**2** jednobarwne K5. Dowód: jeśli jakieś 42 wierzchołki tworzą dobre kolorowanie, leży ono w katalogu, a dołożony 43.
wierzchołek ma energię ≥ 2 (tabela). Jeśli żadne 42 wierzchołki nie są dobre, każdy z 43 podzbiorów 42-elementowych zawiera
jednobarwną K5, a każda K5 leży w dokładnie 38 z nich, więc K5 jest co najmniej ⌈43/38⌉ = 2. Bez warunku pełności znamy tylko
(Lean, Ext656): żaden graf katalogu nie rozszerza się do 43 (energia ≥ 1). Wartość 2 jest osiągana (2 klasy, 4 grafy).
Odpowiednik Skolema: to ścisłe „minimum odległości od zera” dla znanych grafów.

## Oszacowanie wyżarzone (`wyzarzony.py`): kliki niezależne, optymalna gęstość czerwieni
Próg n₁ (największe n z dodatnim logarytmem średniej liczby dobrych kolorowań) wobec R − 1:
(3,3) 10/5, (3,4) 14/8, (3,5) 18/13, (3,6) 23/17, (3,7) 29/22, (3,8) 35/27, (3,9) 41/35, (4,4) 18/17, (4,5) 24/24,
(4,6) 30/35–39, (5,5) 30/42–45. **Wynik negatywny:** dla (3,t) przybliżenie zawyża próg o 5–8, dla (4,6) i (5,5) zaniża o 5–15,
trafia tylko (4,4) i (4,5). Poprawka na korelacje między klikami ma różne znaki w różnych rodzinach, więc prosta kalibracja na
(4,5) nie przenosi się na (5,5). Pełna metoda wnęk dla gęstego układu klik na grafie pełnym nie jest standardowa; bez niej
„wzór wnękowy” byłby dopasowaniem.
