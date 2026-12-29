# Linia kryształu: cykliczne liczby Ramseya (Claude, 28.12.2026)

R_cyc(s,t) = 1 + największe n, dla którego istnieje cykliczne dobre kolorowanie K_n (kolor krawędzi zależy tylko od różnicy
wierzchołków). Pełny przegląd wszystkich zbiorów połączeń, `cyk.c`, przebieg Actions 52391942396.
Δ = R − R_cyc mówi, o ile szkło (dowolne kolorowanie) wygrywa z kryształem (kolorowanie cykliczne).

| (s,t) | R(s,t) | R_cyc | Δ | faza brzegu |
|---|---|---|---|---|
| (3,3) | 6 | 6 | 0 | kryształ |
| (3,4) | 9 | 9 | 0 | pośredni |
| (3,5) | 14 | 14 | 0 | kryształ |
| (3,6) | 18 | 17 | 1 | pośredni |
| (3,7) | 23 | 22 | 1 | szkło |
| (3,8) | 28 | 27 | 1 | szkło |
| (3,9) | 36 | 36 | 0 | kryształ |
| (3,10) | 40–41 | 39 | 1–2 | ? |
| (3,11) | ≥47 | 46 | ≥1 | ? |
| (4,4) | 18 | 18 | 0 | kryształ |
| (4,5) | 25 | 25 | 0 | szkło (ale 1 graf cykliczny jest) |
| (4,6) | 36–40 | 34 | ≥2 | ? |
| (5,5) | 43–46 | 42 | 1 (gdy R=43) … 4 | szkło |

Zmierzone (pełny przegląd, wynik dokładny):
- Dla wszystkich dokładnie znanych R jest Δ ∈ {0, 1}.
- (5,5): cykliczne dobre kolorowanie istnieje dla n = 41, a dla 42–45 nie istnieje. Δ(5,5) = R(5,5) − 42.
- (4,6): Δ ≥ 2 (znany graf Exoo na 35 wierzchołkach, cykliczne kończą się na 33).
  **Reguła „Δ ≤ 1” nie jest więc ogólna** i nie wolno z niej wnioskować R(5,5) = 43.
- Δ nie pokrywa się z fazą: (4,5) jest szkłem, a ma Δ = 0, bo w jego brzegu jest jeden graf cykliczny.

## Test „kryształ + jeden defekt” (wynik negatywny), przebieg Actions 52393377387, `defekt.py`

Hipoteza: brzeg szkła na R−1 to kryształ na R−2 z dołożonym jednym wierzchołkiem. Sprawdzone dla każdego grafu brzegowego
i każdego wierzchołka v, czy G−v jest przechodni wierzchołkowo. Wynik: **0 trafień we wszystkich rodzinach**, także
w (3,8) (477142 grafy), (4,5) (352366) i (5,5,42) (328 klas). Poprawka Δ = 1 nie bierze się z prostego dołożenia
wierzchołka do kryształu; szkło na R−1 ma inną budowę.

## Kryształy na wszystkich grupach (grafy Cayleya), przebieg Actions 52405918911, `cayley.c` + `grupy.g` (GAP SmallGroups)

Pełny przegląd DFS z odcięciem po klikach i oknie stopni, tablice grup sprawdzane (kwadrat łaciński, jedynka, łączność).
(Pierwszy przebieg 52405344783 miał zepsute tablice z GAP-a przez łamanie wierszy; jego wyniki Cayleya są nieważne.)

- (5,5): **żadnego** dobrego grafu Cayleya dla n = 42 (6 grup), 43, 44 (4 grupy), 45 (2 grupy).
- (4,6): żadnego dla n = 34 (2), 35, 36 (14), 37.
- (3,10): żadnego dla n = 39 (2), 40 (14), 41.
Δ nie bierze się więc z „wyboru złej grupy”. Zastrzeżenie: istnieją grafy przechodnie wierzchołkowo, które nie są grafami
Cayleya; tych nie sprawdzaliśmy. Nie sprawdzaliśmy też, czy te wykluczenia są już w literaturze.

## Dalsze pary, cyklicznie (przebieg 52405344783, wyniki ważne — bez GAP-a)

| (s,t) | przegląd n | największe n z kryształem | R_cyc | R | Δ |
|---|---|---|---|---|---|
| (3,10) | 36–42 | 38 | 39 | 40–41 | 1–2 |
| (3,11) | 42–50 | 45 | 46 | 47–50 | 1–4 |
| (3,12) | 48–58 | 48 | 49 | 53–59 | 4–10 |
| (4,6) | 32–39 | 33 | 34 | 36–40 | 2–6 |
| (4,7) | 44–57 | 46 | 47 | 49–58 | 2–11 |
| (4,8) | 54–64 | brak | ? | 59–79 | ? |
| (5,5) | 40–46 | 41 | 42 | 43–46 | 1–4 |
| (5,6) | 54–64 | 56 | ≥57 (przegląd tylko do 64) | 59–85 | ≥2 jeśli R_cyc=57 |

Zmierzone: tam, gdzie R nie jest znane, dolna granica Δ rośnie z rozmiarem: 1, 1, 2, 2, 4. Szkło wygrywa z kryształem
coraz wyraźniej. (5,5) ma najmniejsze możliwe Δ = 1 spośród par nieznanych (tak jak (3,10) i (3,11)).

## Nocny przebieg do n = 128 (`cyk128.c`, Actions 52414920677, limit 1200 s na n)

| (s,t) | przegląd n | wynik | R_cyc | R (literatura) | Δ |
|---|---|---|---|---|---|
| (3,13) | 54–67 | kryształy do 57, brak 58–67 | 58 | 61–68 | 3–10 |
| (4,8) | 54–78 | brak w całym zakresie | ≤ 54 (poniżej 54 nie sprawdzano) | 59–79 | ≥ 5 |
| (4,9) | 66–80 | kryształy do 68, brak 69–80 | 69, jeśli brak też dla 81–104 | 73–105 | ≥ 4 (przy tym zastrzeżeniu) |
| (5,6) | 54–84 | kryształy do 56, brak 57–84 | 57 (dokładnie) | 59–85 | 2–28 |
| (5,7) | 74–86 | kryształy 74, 75, **79**; 76–78 i 80–86 PRZEKROCZONY CZAS | ≥ 80 | 80–133 | ≥ 0 |

Uwagi: dolna granica R(3,13) ≥ 61 pochodzi z arXiv:2603.09172 (2026), górna 68 z Goedgebeur–Radziszowski (2013);
tabela `sprawdzarka.py` nie zawiera (3,13) i może nie mieć najnowszych dolnych granic. Rekord R(4,8) ≥ 59 Exoo–Tatarevic
uzyskali „blokami cyklicznymi”, nie czystym grafem cyklicznym, co zgadza się z brakiem kryształu 54–78.
(5,7): kryształ cykliczny na 79 wierzchołkach dorównuje znanej dolnej granicy 80.
