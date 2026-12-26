# Punkty w równych odstępach na okręgu: cyrkulanty (5,5) dla n = 40…48 (26.12.2026)

Pytanie M. Machury: czy da się udowodnić coś dla 41, 42, 43, 44, 45 punktów w równych odstępach na okręgu, gdy kolor krawędzi zależy od odległości?
`cyr.py` buduje CNF (zmienna d = „odległość d czerwona”, d = 1…⌊n/2⌋) i rozwiązuje go CaDiCaL 3.1.1. Każdy UNSAT ma dowód DRAT sprawdzony przez drat-trim.
| n | wynik |
|---|---|
| 40 | SAT: czerwone odległości {1, 2, 5, 7, 9, 10, 16, 17, 18, 20} (sprawdzone niezależnie: 0 jednokolorowych K5) |
| 41 | SAT: czerwone odległości {1, 4, 6, 8, 11, 12, 14, 18, 19, 20} (sprawdzone niezależnie: 0 jednokolorowych K5) |
| 42–48 | **UNSAT, DRAT VERIFIED** (każde n) |
**Twierdzenie (z certyfikatem):** cyrkulant (5,5) istnieje dla n = 40 i 41, a nie istnieje dla żadnego n od 42 do 48.
Zgadza się to z literaturą i z tabelą luki cyrkulantów w README (§66). To dowód tylko dla układów „zegarowych”.
Ogólnego R(5,5) nie rozstrzyga, bo graf (5,5,42) istnieje, choć nie jest cyrkulantem.
