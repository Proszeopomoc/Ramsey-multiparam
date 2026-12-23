# Test kontrolny R(k,k), 2026-12-23
## Cel i metodologia
Niezależnie wyznaczać pierwsze zero S_k(n), liczby etykietowanych grafów bez kliki i zbioru niezależnego rozmiaru k. Nie podstawiać znanych liczb Ramseya jako warunków zakończenia. Zakres docelowy k=1..10, n=1..50. Dotychczas rzeczywiście wykonano pełną enumerację n=1..7 (kod poniżej), ponownie zweryfikowaną przed tym commitem.
## Wyniki
Kolumny k=1..10:
```
n=1 0 1 1 1 1 1 1 1 1 1
n=2 0 0 2 2 2 2 2 2 2 2
n=3 0 0 6 8 8 8 8 8 8 8
n=4 0 0 18 62 64 64 64 64 64 64
n=5 0 0 12 892 1022 1024 1024 1024 1024 1024
n=6 0 0 0 22484 32424 32766 32768 32768 32768 32768
n=7 0 0 0 923012 2028536 2096310 2097150 2097152 2097152 2097152
```
Pierwsze zera 1,2,6 uzyskane niezależnie przez enumerację. R(4,4)=18 jest znaną wartością referencyjną, nie wynikiem tego eksperymentu.
## Faktoryzacje zweryfikowane SymPy
62=2*31; 892=2^2*223; 22484=2^2*7*11*73; 923012=2^2*29*73*109.
1022=2*7*73; 32424=2^3*3*7*193; 2028536=2^3*253567.
32766=2*3*43*127; 2096310=2*3*5*69877; 2097150=2*3*5^2*11*31*41.
Powtórzenia 7,31,73 są obserwacją, nie predyktorem zera.
## Kod odtwarzający (Python)
```python
from itertools import combinations
from sympy import factorint
for n in range(1,8):
    e={x:i for i,x in enumerate(combinations(range(n),2))}
    total=1<<len(e)
    out=[]
    for k in range(1,11):
        # Maski wszystkich potencjalnych monochromatycznych klik.
        masks=[sum(1<<e[x] for x in combinations(v,2)) for v in combinations(range(n),k)]
        if not masks: c=total
        elif k<=2: c=0 # Każda klika jedno- lub dwuwierzchołkowa jest monochromatyczna.
        else: c=sum(all(g&m not in (0,m) for m in masks) for g in range(total))
        out.append(c)
    print(n,out)
    print([factorint(c) if c else None for c in out])
```
## Komentarze i dalszy plan
A(n)=2^binom(n,2) nie zależy od k; jego modularne orbity nie rozróżniają rodzin. Powrót do 1 modulo p zachodzi wtedy i tylko wtedy, gdy ord_p(2) dzieli binom(n,2). Wcześniejszy plik modular_orbits_2_50.md zawiera raport tych badań, nie dowód Ramseya; jego liczb nie zweryfikowano ponownie w tym commicie. S_k(n) modulo p może znikać także dla dodatniej liczebności, więc pojedyncze zero modularne nie jest dowodem globalnym. Pierwsze zero S_k jest absorbujące przez dziedziczność podgrafów indukowanych. Następny test: operator zależny od k, niezależne wyznaczenie 18 bez podstawiania wartości i bez pełnej enumeracji wszystkich etykietowanych grafów; następnie identyczna reguła dla k=5. Analiza faz, okresów, zagęszczeń i luk do n=50 pozostaje otwarta. Brak formalizacji Lean i dowodu nowej metody. Nie zmieniano main.
