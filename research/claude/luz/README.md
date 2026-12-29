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
