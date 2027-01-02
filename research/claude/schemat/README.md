# Schemat obciążenia: wzór odczytany z tabeli (pomysł M. Machury)

Każdy krok po tabeli dzieli wierzchołki na część czerwoną p i niebieską 1−p; wąskim gardłem są pola (2,t) i (s,2), gdzie mieści się t−1 i s−1.
Obciążenie L(s,t,n) = min_p max( (n−s+2)p^(s−2)/(t−1), (n−t+2)(1−p)^(t−2)/(s−1) ). Model: L(s,t,R−1) = a + b·ln R, dwie liczby dopasowane do 9 znanych pól.

- `obciazenie.py`, `porownanie.py`, `plansza.py`; wyniki `wynik_*.txt`; `plansza_schemat.png`.
- Ukrywanie po jednym polu: średni błąd 3,8%. Pola nieznane: 64 z 65 w znanych granicach (z wąskich 14 z 15), wyjątek (3,10).
- Rywal o tej samej liczbie parametrów (potęga dwumianu): błąd 4,7%, 61 z 65 (11 z 15).
- (5,5): 44,1 (43,5–44,7 po ukrywaniu). Model przybliżony, NIE dowód; nie rozstrzyga 43/44/45/46.
- `tabela50.py`: tabela do (50,50), `tabela50.csv`, `kary50.csv`, `tabela50.png`. Znane pola dokładne, (5,5)=43 założone, reszta z modelu (a = 0,7929, b = 0,1189), jedno pole przycięte ((3,10): 42 → 41). To ekstrapolacja, nie wartości liczb Ramseya.

## Fala i miejsca kary (pytanie M. Machury, 2.01.2027; `fala.py`, `fala.png`)
- Fala (linie równych liczb wokół lewego górnego rogu) jest już w tabeli bez kar (Pascal). Kary tylko rozsuwają jej pasy.
- Gładki rozkład kar poza znanymi polami pochodzi z modelu, więc nie jest dowodem. Znane pola są poszarpane: udział kary w (4,5) wynosi 21,9%, w modelu obok 12–16%.
- Ścisły związek: jeśli każda kara poza brzegiem wynosi co najwyżej e·(lewe+górne), to R(s,t) >= (1-e)^(s+t) C(s+t-2,s-1), więc lim R(k,k)^(1/k) >= 4(1-e)^2; przy karach co najmniej d·(suma) wychodzi granica górna 4(1-d)^2.
  Ze znanych granic stałej [1,4142; 3,7992] wynika: gdzieś w tabeli udział kary przekracza dowolną liczbę mniejszą niż 2,5%, i nie może wszędzie przekraczać 40,5%. Model daje ok. 28% przy (50,50).
