# Czy da się to policzyć samymi liczbami? (pytanie M. Machury) – wynik negatywny dla (4,5)

- `kappa.cpp`, `kappa.py` → `wynik_kappa.txt`: strata krawędzi κ przy sklejaniu. Minimum prawie zawsze 0, także dla n = 24 w (4,5).
- `cechy.cpp`, `lp.py` → `wynik_lp.txt`: wszystkie tożsamości liniowe na podgrafach do 2, 3, 4 wierzchołków (rozdzielne między stronami), pełne listy (3,5) i (4,4): n = 28 wykluczone, n = 27, 26, 25 przepuszczone. Kontrola: K = 2 odtwarza `prawo_tabel`, n = 24 przepuszczone (grafy istnieją).
