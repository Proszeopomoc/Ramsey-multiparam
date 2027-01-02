# Głębokość szczebli kary (M. Machura: nie zapominać o całym kontekście kar; 2.01.2027)

Kara = lista rozmiarów, które muszą zginąć. `glebokosc.py`: ilu nowych wierzchołków naraz (spoza pełnego szkieletu) trzeba, żeby dany rozmiar zginął. Limity z tabeli są zawsze dołączone. Dotyczy grafów zawierających pełny szkielet.

Wynik lokalny: `wynik_lokalny.txt`. (3,4) n=9: 1. (3,6) n=19: 1, n=18: 3. (3,7) n=24: 4, n=23: przechodzi 4, ginie przy pełnym zestawie. (4,5) n=31: 1; n=30, 29: przechodzi 1; n=28..25: przechodzi 3, dalej limit czasu.
Dłuższe próby: workflow `glebokosc`.
