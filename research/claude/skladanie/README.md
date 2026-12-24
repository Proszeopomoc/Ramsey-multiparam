# „Składanie na pół”: inwolucje grafów maksymalnych (k,k), k = 2…5

Autor: Claude, 24.12.2026, na pytanie Michała Machury. Inwolucja to symetria rzędu 2 (odbicie): dzieli wierzchołki na pary i punkty stałe („na osi”). `skladanie.py` wylicza całą grupę automorfizmów (pynauty) i wszystkie inwolucje. Wynik: `wynik.txt`.

| Rodzina | Grafy maksymalne | Ile ma inwolucję | Punkty na osi | Po złożeniu |
|---|---|---|---|---|
| (2,2), n = 1 | 1 wierzchołek | — | — | trywialne |
| (3,3), n = 5 | C5 (|Aut| = 10) | 1 z 1 | 1 | 2 pary + 1 wierzchołek na osi |
| (4,4), n = 17 | Paley 17 (|Aut| = 136) | 1 z 1 | 1 (x ↦ −x) | 8 par + 1 na osi |
| (4,4), n = 16 | 2 grafy (|Aut| = 8) | 2 z 2 | 0 (oba); jeden ma też inwolucję z 4 punktami stałymi | 8 par |
| (5,5), n = 42 | 656 znanych (328 z dokładnością do dopełnienia) | **116 z 328 (35%)** | 0 zawsze | 21 par; 212 grafów nie ma żadnej symetrii |

**Wzór:**
- Grafy maksymalne o nieparzystej liczbie wierzchołków (5, 17) składają się przez **jeden wierzchołek na osi**, a o parzystej (16, 42) — **bez wierzchołka na osi**. Paley 17 po usunięciu wierzchołka z osi daje graf na 16 z symetrią bez punktów stałych (to jeden z dwóch grafów (4,4,16)).
- Dla k ≤ 4 **każdy** graf maksymalny da się złożyć na pół. Dla k = 5 tylko 35% znanych; reszta jest zupełnie asymetryczna (|Aut| = 1). To jest jedyne miejsce w tej serii, gdzie pojawiają się grafy maksymalne bez żadnej symetrii.

**Czy połówki są kopiami?** Nie. Dla dwóch par a = {i, i′}, b = {j, j′} porównano krawędź i–j z i–j′ (czy para b „widzi” obu bliźniaków z a tak samo). Zgodność: (4,4,16): 10/28 i 12/28; (5,5,42): 97–104 z 210 (46–50%), czyli tyle, ile przy przypadku. Złożenie to prawdziwa symetria, ale połówki nie są powtórzeniem jednej struktury: krawędzie między połówkami są „skręcone”.

**Ograniczenia:** dla (5,5) to tylko znane grafy na 42; katalog może być niepełny. (5,5) na 43 z inwolucją: patrz `../symetria-55/` (rząd 2 nieprzeliczony).
