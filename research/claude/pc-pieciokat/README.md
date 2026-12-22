# P(5,5) przy n = 21–23 na PC

Autor: Claude, 22.12.2026. Pytanie: czy P(5,5) ≤ 23? Wtedy każdy kontrprzykład na 43 miałby 5 rozłącznych pięciokątów (43, 38, 33, 28, 23), a nie 4.

- `gen_cnf.py`: ten sam CNF co `../pieciokat-prog/prog.py --cnf`, bez pysat. Sprawdzone: dla (4,5,16) plik ma ten sam SHA-256 (10913e5c…) co CNF z certyfikatu DRAT.
- `cadical.exe`: CaDiCaL rel-1.5.3 (ta sama wersja co w pysat), skompilowany tu na Windows; suma w `SHA256.txt`. Nic nie trzeba instalować.
- `uruchom.ps1`: n = 21, 22, 23, po 2 ziarna, razem 6 procesów w tle.
- `dekoduj.py s t n plik`: wynik SAT → graph6 i niezależne sprawdzenie (`../pieciokat-prog/sprawdz.py`).

Wynik UNSAT na PC nie ma certyfikatu. Przy UNSAT trzeba go powtórzyć z dowodem DRAT (`../pieciokat-prog/certyfikat.sh`).

Wyniki zapisuje `wyniki.md`.
