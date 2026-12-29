# Przełącznik wciśnięty do połowy (pomysł M. Machury, 29.12.2026)

**Pytanie.** Czy między n a n+1 wierzchołkami istnieje stan pośredni: nowy wierzchołek połączony tylko z k z n wierzchołków?
Mierzymy brak b = n − k_max (b = 0: graf się rozszerza). Kalibracja na dwóch poziomach: n = R−2 (przejście, które klika)
i n = R−1 (przejście, które nie klika): (4,4) 16 i 17, (3,6) 16 i 17, oraz (5,5) 42.

**Wynik (twierdzenie, trywialne):** zawsze b ≤ 1. Dowód: nowy wierzchołek v′ jako kopia dowolnego w (te same kolory do
wszystkich poza w, bez krawędzi v′w); każda klika przez v′ jest kliką przez w, a takiej złej nie ma. Zatem na progu
(n = R−1) zawsze b = 1 dokładnie, dla każdej rodziny — „przełącznik” zawsze daje się wcisnąć do (n−1)/n i nigdy dalej.

**Pomiar (lokalnie, potem Actions `polowa`):** (4,4,16): b=0 dla 1 z 2 grafów, (4,4,17): b=1; (3,6,16): b=0 dla 28 z
pierwszych 300, (3,6,17): b=1 dla wszystkich 7; (5,5,42): b=1 (pierwsze 5).

**Wniosek: negatywny.** Stanu pośredniego w liczbie krawędzi nie ma — przejście jest skokiem (jak przejście pierwszego
rodzaju). Jedyną nietrywialną „odległością od kliknięcia” pozostaje energia pełnego dołączenia (`energia/`: ≥ 2 złe K5
dla (5,5,42)). Ciekawostka z poziomu R−2: tylko część grafów się rozszerza (np. ~9% dla (3,6,16)).
