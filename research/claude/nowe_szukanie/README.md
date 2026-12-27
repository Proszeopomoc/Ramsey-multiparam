# Nowe sposoby szukania: zasada kalibracji i pierwszy kandydat (27.12.2026)
**Zasada:** metodę uznajemy za wartą puszczenia na 43 tylko wtedy, gdy najpierw **sama od zera znajdzie** jakiś graf (5,5,42) albo zawiera znane grafy w swojej przestrzeni.
Dotychczas oblały ją: wyżarzanie losowe (minimum ok. 90 złych K5 na 42), probSAT i CaDiCaL na typie symetrii 2:21 (116 znanych rozwiązań, nic nie znaleziono), zegar + obcy (UNSAT do 33+9).

## Kandydat 1: „zegar z dwoma rodzajami wierzchołków” (`dwa.py`)
Kolor ij = A[d], gdy x_i = x_j, albo B[d], gdy x_i ≠ x_j. Wady zegara zależą tu od etykiet wierzchołków, a nie są losowe.
- SAT dla n = 42 i 43: brak wyniku w 240 s.
- Kalibracja: zgodność znanych grafów z tym modelem (ułożenie z wyżarzania, etykiety i profile dobierane naprzemiennie, 60 grafów) wynosi średnio 0,847, max 0,929, przy 0,82 dla jednego zegara. Żaden graf nie przekracza 0,95.
**Wniosek: kandydat oblał kalibrację.** Znane grafy nie leżą w tej przestrzeni, więc wynik przy 43 nic by nie znaczył. Nie puszczamy go na Actions.
