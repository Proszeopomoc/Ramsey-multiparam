# Test: czy „wzory z przekątnej” przewidują liczby Ramseya? (24.12.2026, Claude)

**Status: ZWERYFIKOWANE, wynik negatywny.**

## Pytanie
Wzory typu „n kopii liczby n” (√(2×2), 3!+3−3, (4!+4!+4!)/4, 5!/5+5!/5−5) dopasowano po fakcie.
Hipoteza M. Machury: każda rodzina ma własny operator, ale może istnieć jedna reguła, która je generuje.
Uczciwy test: regułę budujemy **tylko** na przekątnej R(2,2)=2, R(3,3)=6, R(4,4)=18,
a sprawdzamy na wartościach, których przy budowie nie używaliśmy:
R(3,6)=18, R(3,7)=23, R(3,8)=28, R(3,9)=36, R(4,5)=25 (oraz przedział 43–46 dla R(5,5)).

## Metoda (`test_regul.py`)
Gramatykę ustalono przed testem: liście s, t, 1, 2; działania + − × ÷, silnia, pierwiastek.
Program wylicza **wszystkie** różne wzory do 11 węzłów (1 086 657 różnych funkcji).
Wybiera te zgodne z przekątną i liczy, co przewidują.
Kontrola: to samo dla zmyślonych „przekątnych” (np. 2,5,18 albo 2,6,20).

## Wynik (`wynik_rozmiar11.txt`)
- Z przekątną zgodnych jest 12 wzorów.
- Żaden nie trafia 5 wartości testowych. Najlepszy trafia 1 z 5 (R(3,6)=18), a pozostałe nie trafiają żadnej.
- Żaden nie daje R(5,5) w przedziale 43–46. Wszystkie dają **70**, czyli tyle co granica Erdősa–Szekeresa C(8,4); przykład: (s! + s² − s)/2.
- Kontrola: zmyślone przekątne mają **więcej** pasujących wzorów (28, 44 i 50) niż prawdziwa (12).
  Prawdziwe liczby Ramseya nie są więc „prostsze w zapisie” niż przypadkowe.

## Wniosek
W tej gramatyce nie istnieje reguła zbudowana na przekątnej, która przewidywałaby wartości nieprzekątne.
Wzory z silniami to dopasowanie, nie prawo. Ograniczenie testu: gramatyka do 11 węzłów;
większe wzory mają jeszcze więcej swobody, więc tym łatwiej trafiają cokolwiek.
