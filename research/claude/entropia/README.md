# Entropia resztkowa dobrych kolorowań

Claude, 28.12.2026. Przebieg GitHub Actions 52335859189 (`entropia.yml`), wynik: `wyniki_52335859189.txt`.

N(n) = liczba (s,t)-dobrych kolorowań K_n z etykietami = Σ_G n!/|Aut(G)| po pełnym katalogu McKaya
(grupy automorfizmów: nauty przez pynauty). Dla n ≤ 7 sprawdzone przeglądem wszystkich 2^C(n,2) kolorowań: zgodne.

* entropia na krawędź s(n) = log2 N / C(n,2) (1 bit = brak więzów);
* entropia konfiguracyjna s_k(n) = (log2 N − log2 n!) / C(n,2): odejmuje samo przenumerowanie wierzchołków.
  s_k < 0 znaczy, że wszystkie dobre kolorowania to przenumerowania bardzo niewielu, bardzo symetrycznych grafów.

| rodzina | R | ładunek | maks. s_k (przy n) | maks. N (przy n) | s_k na brzegu n = R−1 |
|---|---|---|---|---|---|
| (3,4) | 9 | 1 | +0,142 (5) | 8 | −0,043 |
| (3,5) | 14 | 0 | +0,217 (8) | 11 | −0,073 |
| (3,6) | 18 | 2 | +0,263 (10) | 15 | +0,014 |
| (4,4) | 18 | 0 | +0,376 (9) | 14 | −0,052 |

Odczyt: entropia konfiguracyjna rośnie, osiąga maksimum mniej więcej w połowie drogi do R (n ≈ R/2), a potem spada.
Na brzegu rodziny o zerowym ładunku ((3,5), (4,4)) mają s_k < 0: zostaje „kryształ”, a cała entropia to obroty
i przenumerowania. (3,6) z ładunkiem 2 ma na brzegu nadal s_k > 0, czyli resztkę „cieczy”, co zgadza się z jej
miękkimi krawędziami i jednym skupiskiem. Analogia: entropia resztkowa lodu (Pauling), tu liczona dokładnie.

## Pytanie otwarte: czy (5,5) zachowuje się jak pozostałe rodziny? (`brzeg.py`)

Entropia konfiguracyjna s_k na warstwie brzegowej n = R − 1:

| rodzina | (3,4) | (3,5) | (3,6) | (3,7) | (3,8) | (3,9) | (4,4) | (4,5) | **(5,5), n = 42, katalog 656** |
|---|---|---|---|---|---|---|---|---|---|
| s_k | −0,043 | −0,073 | +0,014 | +0,032 | +0,054 | −0,013 | −0,052 | +0,067 | **+0,0105** |

Dla rodzin z pełnymi danymi na wszystkich warstwach: przy R − 2 s_k ∈ [−0,017, +0,093], przy R − 3 i R − 4 s_k ≥ +0,087 (przy bardzo małych n entropia znów spada, bo maksimum jest przy n ≈ R/2).

Odczyt (przesłanka, nie dowód): jeśli katalog 656 jest pełny, to (5,5,42) ma entropię typową dla warstwy R − 1 lub
R − 2 i nietypową dla R − 3 i R − 4. To jest zgodne z R(5,5) = 43 (przypuszczenie większości) i z 44, a słabo zgodne
z 45 i 46. Zastrzeżenia: (1) jeśli katalog jest niepełny, prawdziwa entropia jest większa i wniosek upada;
(2) to tylko cztery rodziny z pełnymi danymi; (3) w dużych rodzinach entropia brzegowa rośnie ((3,7) → (3,8) → (4,5)),
a (5,5,42) jest od nich niższa, co można też czytać jako wskazówkę niepełności katalogu albo większej sztywności (5,5).
