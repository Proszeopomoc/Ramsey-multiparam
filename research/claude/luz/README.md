# Luz = rekonfiguracja dobrych kolorowań (M. Machura + GPT, sprawdził i policzył Claude, 29.12.2026)

Przebieg Actions 52602132993 (`luz.c`, workflow `luz`), wyniki w `wyniki/luz_actions.txt`, wykres `wyniki/luz.png`.

**Liczby GPT dla (5,5,42) potwierdzone co do jednej:** L1 średnio 6,220 (0,722% krawędzi), rozkład 2:4 3:8 4:12 5:24
6:136 7:128 8:16; pary cz+nb 2837 (GPT: 2836 — różnica jednej pary, do wyjaśnienia), w tym twarda+miękka 136, twarda+twarda 0;
po usunięciu 1 wierzchołka 11,432, 2 wierzchołków 16,910.

**Wszystkie rodziny przy n = R−1:** kryształy (3,5), (3,9), (4,4): L1 = 0; szkła (3,6) 3,71, (3,7) 6,44, (4,5) 9,08 (próbka
20000), (3,8) 7,59 (próbka 20000), (4,6) 4,16 (37 znanych), (5,5) 6,22; (3,4,8) 3,67.

**Twierdzenia (Lean, CI zielone):**
- `Luz.lean` — `miekka_zawezenie`: dołożenie wierzchołków nigdy nie odblokowuje krawędzi; `licz_luz_wierzcholek`:
  L1(G_{n+1}) ≤ L1(G_n) + n (pomysł GPT, dowód Claude).
- `DwieTwarde.lean` — `dwie_twarde`: dwie twarde krawędzie przeciwnych kolorów nigdy nie dają dobrego przełożenia
  podwójnego (w danych 0 takich par we wszystkich 12 rodzinach; GPT zauważył to dla (5,5,42), tu dowód ogólny).

**H-luz (wymiana kolorów w pętli naprzemiennej, zachowuje stopnie):** kryształy 0 (zgodnie z hipotezą), ale szkła też
rzadko: (5,5,42) średnio 0,10 (296/328 grafów bez żadnej), (4,6) 0, (4,5) 0,37, (3,8) 0,32. Luz szkieł pochodzi więc
głównie z pojedynczych krawędzi miękkich, nie z pętli długości 4. Hipoteza w wersji „pętle niosą luz”: negatywna.

**Utrata luzu (5,5):** 40 → 41 → 42: 16,91 → 11,43 → 6,22 (warstwy 40, 41 to podgrafy znanych 42 — populacja
obciążona; ekstrapolacja ≈ 1 przy 43 nie jest dowodem). Uwaga: (4,4,16) ma L1 = 0, a jednak rozszerza się do 17 —
zerowy luz nie wyklucza rozszerzenia.

## Czy zerowy luz = „kryształek”? (pomysł M. Machury), `symetria.py`, przebieg Actions 52609183365
Na poziomie rodzin (n = R−1): kryształy ⇔ L1 = 0 w 10/10 rodzin. Na poziomie pojedynczych grafów w rodzinach szklanych:
- (3,7,22): 4 grafy z L1 = 0 mają średnio log2|Aut| = 2,70 i 5,25 orbit; pozostałe 187: 0,29 i 19,22 — silnie za hipotezą;
- (4,5,24), cały katalog 352 366: 104 grafy z L1 = 0: log2|Aut| 0,55, orbit 19,40 vs 23,63 — w tę samą
  stronę, ale ok. 2/3 grafów z L1 = 0 ma trywialną grupę automorfizmów; prawdopodobieństwo L1 = 0 rośnie z |Aut|
  (≈0,01% przy |Aut| = 1, kilka–kilkadziesiąt % przy |Aut| ≥ 3);
- przeciwny trend też istnieje: najbardziej symetryczne grafy (3,6,16) i (4,5,24) mają największy luz (L1 = 20–24);
- (5,5,42): brak grafów z L1 = 0; Spearman(L1, log|Aut|) = −0,35 (słaby).
- (3,8,27), cały katalog 477 142: 289 grafów z L1 = 0; udział L1 = 0 przy |Aut| = 2 to 1,2%, przy |Aut| = 1 tylko 0,1%
  (12× więcej), ale ok. 90% grafów z L1 = 0 nie ma żadnej symetrii.
Wniosek: symetria zwiększa szansę zamrożenia (3,7: silnie; 4,5 i 3,8: kilka–kilkanaście razy), ale luz nie jest funkcją
samej symetrii.
