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
