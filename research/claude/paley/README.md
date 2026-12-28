# Grafy Paleya: arytmetyka (dzeta przez Weila) a liczba wierzchołków

Claude i M. Machura, 28.12.2026. `paley.c` liczy dokładnie ω(P_p) dla liczb pierwszych p ≡ 1 mod 4 (wynik do p = 1000:
`omega_do1000.txt`; sprawdzone niezależnie networkx dla p = 197, 293, 401, 509, 601). Workflow `paley.yml`.

**Most do dzety (to jest matematyka, nie analogia).** W grafie Paleya P_p krawędź łączy x, y, gdy x − y jest resztą
kwadratową mod p. Kliki kontrolują sumy charakterów, a te hipoteza Riemanna dla krzywych nad ciałami skończonymi
(twierdzenie Weila) ogranicza przez ok. √p. Jeśli ω(P_p) < k, to R(k,k) > p.

| k | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|
| Paley (p ≤ 1000): R(k,k) > | 5 | 17 | 37 | 101 | 109 | 281 | 373 | 797 |
| najlepsza znana dolna granica R(k,k) ≥ | 6 | 18 | 43 | 102 | 205 | 282 | 565 | 798 |

**Obserwacja (z literaturą).** Dla k = 3, 4, 6, 8, 10 graf Paleya daje dokładnie najlepszą znaną dolną granicę
(Greenwood–Gleason 1955 dla P17, Burling–Reyner 1972 dla P281). Dla k = 7, 9 najlepsze granice 205 i 565 daje
„podwojenie” grafu Paleya (Shearer; Mathon 1987): z Q_p graf H_p na 2p + 2 wierzchołkach w R(α_p + 2, α_p + 2)
(Q101 → 205, Q281 → 565). **Jedynym wyjątkiem dla k ≤ 10 jest (5,5):** Paley daje 38 (P37), podwojenie P17 daje 37,
a najlepsza granica 43 pochodzi z nieregularnego kolorowania Exoo bez symetrii.

**Odczyt fizyczny (hipoteza).** Grafy Paleya to „kryształy”: wierzchołkowo i krawędziowo przechodnie, a P5, P17, P101
są rozwiązaniami izolowanymi. Grafy (5,5,42) mają |Aut| ≤ 2 i zamarzają przez frustrację, jak szkło. Wśród k ≤ 10
(5,5) jest jedynym przypadkiem, w którym bezpostaciowe kolorowanie bije arytmetyczne. Arytmetyka (dzeta przez Weila)
liczy więc wierzchołki tam, gdzie granica jest kryształem, a dla (5,5) daje tylko 38.

**Skala.** ω(P_p)/log₂ p rośnie od ok. 0,9 do 1,3 przy p ≤ 1000 (Weil: ω ≤ ok. √p, tu √p ≈ 30, czyli daleko powyżej).
Dla tak małych p porównanie z grafem losowym jest niepewne.
