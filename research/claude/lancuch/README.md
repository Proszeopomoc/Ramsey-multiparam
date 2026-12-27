# Graf rozciągnięty w łańcuch (27.12.2026)

Pomysł M. Machury: ustawić wierzchołki w jednej linii tak, by kolor krawędzi zależał (prawie) tylko od odległości w łańcuchu |i−j|.

## 1. Obserwacja: jak dobrze znane grafy dają się rozciągnąć (`lan.c`, wyżarzanie 4×400 000 kroków)
| | zgodność z łańcuchem |
|---|---|
| 328 grafów (5,5,42) | 74,0%–95,9%, średnio 82,6% |
| losowe o tych samych stopniach (60) | 73,3%–75,4%, średnio 74,1% |
- 320 z 328 grafów jest lepszych od **każdego** grafu losowego.
- Najlepszy jest graf nr 42 (95,9%), ten sam, który ma Δ = 2 we wzorze cienia. Drugi graf z Δ = 2 (nr 256) ma 85%, więc to raczej zbieg okoliczności.
- Łańcuchy wszystkich 328 grafów są różne, ale niektóre pary różnią się tylko w 1 z 41 pozycji.
- `full.txt` zawiera zgodność i łańcuch (R/B dla d = 1…41) dla każdego grafu.

## 2. Twierdzenie (z certyfikatem): łańcuch dokładny, `top.py`
Kolorowanie K_n, w którym kolor zależy **tylko** od |i−j| (macierz Toeplitza):
- n = 41: istnieje, czerwone odległości {4,6,7,8,9,11,12,14,18,20,21,23,27,29,30,32,33,34,35,37}. Sprawdzone niezależnie: 0 jednokolorowych K5.
- n = 42, 43, 44: **UNSAT, DRAT VERIFIED**.
Łańcuch na n zawiera łańcuch na n−1, więc nie ma go dla żadnego n ≥ 42.
Granica jest ta sama co dla okręgu (cyrkulantów): 41. Prawdziwe grafy (5,5,42) to łańcuch „z błędami”, zgodny w 74–96%.
