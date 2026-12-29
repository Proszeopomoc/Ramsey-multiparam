# Weryfikacja propozycji „wspólne sąsiedztwa krawędzi” (Astra/GPT, 29.12.2026), sprawdził Claude

Propozycja: x_e = liczba jednobarwnych trójkątów przez krawędź e w jej kolorze = rozmiar wspólnego sąsiedztwa w tym
kolorze, które jest grafem (3,5) (bez trójkąta, α ≤ 4), więc x_e ≤ 13. Z `trojki43` (≥ 2860 trójkątów) Σ x_e ≥ 8580.

**Sprawdzone (`sprawdz35.py`, pełna generacja grafów (3,5) przez dokładanie wierzchołka):**
- liczby klas (3,5) na 10/11/12/13 wierzchołkach: 313/105/12/1 (zgodne z katalogiem McKaya);
- wzorzec I (indukowany C5 + wierzchołek z jednym sąsiadem na nim) występuje w 429 z 431; wyjątki tylko na 10
  wierzchołkach: C5 ∪ C5 (2-regularny) i C5[2K1] (4-regularny, 20 krawędzi);
- najmniejsza liczba indukowanych C5: 2, 8, 20, 52 dla n = 10..13 (teza p ≥ 2(n−9) prawdziwa, z zapasem).
**Arytmetyka (poprawna):** ≥ ⌈453/4⌉ = 114 krawędzi z x_e ≥ 10; jeśli wzorzec I wykluczony, ≥ 453 krawędzi z x_e = 10
i wnętrzem-wyjątkiem; Σ p_e ≥ 906 (przy tym rozumowaniu ograniczenie jest ostre).

**Kalibracja na (5,5,42) (`kalibracja42.py`, 328 grafów):** rozkład x_e: 6:524, 7:15670, 8:91164, 9:67088, 10:47578,
11:23618, 12:30694, 13:6072; średnio 329 krawędzi z x_e ≥ 10 na graf (próg z tego rachunku dla 43: 114); 9572 takich
krawędzi (~29 na graf) ma wnętrze-wyjątek. Trójkąty jednobarwne: 2666–2676.

**Ocena.** Liczby prawdziwe, ale ograniczenie 114 jest daleko od sprzeczności (prawdziwe grafy przy 42 mają ~3× więcej).
Równoważność R(5,5)=43 ⇔ B1∧B2∧B3 jest przeformułowaniem: wykluczenie wzorca I (obecnego w 429/431 wnętrzach) jest
w zasadzie całym problemem. Wartość: krok „≥ 114” i „≥ 453 przy wykluczonym I” to dobre małe ogniwa do Lean.
Pierwszeństwo nieustalone (wspólne sąsiedztwa krawędzi są klasyczne w pracach o R(5,5)).
