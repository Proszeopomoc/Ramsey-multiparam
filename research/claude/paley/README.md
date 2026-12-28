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

**Obserwacja.** Dla parzystych k = 4, 6, 8, 10 (i dla k = 3) graf Paleya daje dokładnie najlepszą znaną dolną granicę.
Dla nieparzystych k = 5, 7, 9 nie: tam najlepsze granice pochodzą z innych konstrukcji. Liczbowo 205 = 2·102 + 1
i 565 = 2·282 + 1 (warto sprawdzić, jaka konstrukcja za tym stoi); 43 z kolorowania Exoo nie ma tej postaci.

**Odczyt fizyczny (hipoteza).** Grafy Paleya to „kryształy”: wierzchołkowo i krawędziowo przechodnie, a P5, P17, P101
są rozwiązaniami izolowanymi (zamrożonymi). Grafy (5,5,42) mają |Aut| ≤ 2 i zamarzają przez frustrację, jak szkło.
Przekątna miałaby więc falę parzysto-nieparzystą: parzyste k z arytmetycznym kryształem na granicy, nieparzyste bez.
To pasuje do hipotezy H-W2 (fala). Jeśli dla nieparzystych k najlepsze kolorowania nie są arytmetyczne, to dla (5,5)
żadna „formuła dzeta” nie wyznaczy liczby wierzchołków wprost; może najwyżej dać dolną granicę (37).

**Skala.** ω(P_p)/log₂ p rośnie od ok. 0,9 do 1,3 przy p ≤ 1000 (Weil: ω ≤ ok. √p, tu √p ≈ 30, czyli daleko powyżej).
Dla tak małych p porównanie z grafem losowym jest niepewne.
