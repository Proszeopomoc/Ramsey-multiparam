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
