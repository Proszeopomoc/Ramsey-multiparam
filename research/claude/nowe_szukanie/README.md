# Nowe sposoby szukania: zasada kalibracji i pierwszy kandydat (27.12.2026)
**Zasada:** metodę uznajemy za wartą puszczenia na 43 tylko wtedy, gdy najpierw **sama od zera znajdzie** jakiś graf (5,5,42) albo zawiera znane grafy w swojej przestrzeni.
Dotychczas oblały ją: wyżarzanie losowe (minimum ok. 90 złych K5 na 42), probSAT i CaDiCaL na typie symetrii 2:21 (116 znanych rozwiązań, nic nie znaleziono), zegar + obcy (UNSAT do 33+9).

## Kandydat 1: „zegar z dwoma rodzajami wierzchołków” (`dwa.py`)
Kolor ij = A[d], gdy x_i = x_j, albo B[d], gdy x_i ≠ x_j. Wady zegara zależą tu od etykiet wierzchołków, a nie są losowe.
- SAT dla n = 42 i 43: brak wyniku w 240 s.
- Kalibracja: zgodność znanych grafów z tym modelem (ułożenie z wyżarzania, etykiety i profile dobierane naprzemiennie, 60 grafów) wynosi średnio 0,847, max 0,929, przy 0,82 dla jednego zegara. Żaden graf nie przekracza 0,95.
**Wniosek: kandydat oblał kalibrację.** Znane grafy nie leżą w tej przestrzeni, więc wynik przy 43 nic by nie znaczył. Nie puszczamy go na Actions.

## Kandydat 2: „częściowy zegar” (czyste odległości + dowolne pozostałe), pierwszy, który zdał kalibrację
Ułożenie na okręgu dla wszystkich 328 grafów (`ulozenia_328.txt`, wyżarzanie 4 × 400 000 kroków).
Odległość d jest „czysta”, gdy wszystkie cięciwy długości d mają jeden kolor. Liczba czystych odległości na graf (rozkład dla 0, 1, …, 12):
88, 64, 47, 34, 42, 21, 10, 5, 8, 2, 2, 2, 3. Maksimum to 12 (np. graf 255: C = {2,3,5,6,7,8,9,10,14,15,20,21}).
- SAT „co najmniej k czystych” (`czesc.py`), n = 42: k = 12 i k = 8 bez wyniku w 280 s.
- Ustalone C (z grafu 255), kolory s dowolne (`zbiorC.py`): bez wyniku w 200 s.
- **Ustalone C i kolory s z grafu 255 (12 bitów „zarodka”): SAT w 3 s.** Wyliczono 40 różnych rozwiązań: wszystkie poprawne i wszystkie w katalogu.
**Wniosek:** zarodek 12 czystych cięciw z kolorami wystarcza, żeby solver w kilka sekund odbudował grafy (5,5,42). To pierwsza metoda, która zdaje kalibrację.
Problem przy 43: trzeba zgadnąć zarodek (C, s). Wszystkich możliwości jest ok. C(21,12)·2¹² ≈ 1,2·10⁹. Dla 6 losowych C przy 43 i dowolnych s: bez wyniku w 60 s.
Następny krok: katalog zarodków ze wszystkich 328 grafów (z dokładnością do mnożników Z_n), ich wspólne cechy, potem testowanie zarodków o tych cechach przy 43 (ok. 3 s na zarodek, tysiące na GitHub Actions).
