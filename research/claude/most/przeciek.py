#!/usr/bin/env python3
"""Claude, 1.01.2027: gdzie most przecieka. Regularne konfiguracje na n = (górna granica mostu) - 1
przy PRAWDZIWYCH (z katalogów) skrajnych liczbach krawędzi sąsiedztw. Rachunek dokładny na liczbach całkowitych."""
# (3,6) na n=18: okno R(3,5)=14 -> d >= 18-14 = 4, d <= 5; e(3,6,17)=40 (katalog) -> e >= ceil(18*40/16)=45 = 18*5/2 -> 5-regularny
e = -(-18*40//16); print("(3,6), n=18: e >=", e, " i e <=", 18*5//2, "-> dokładnie 5-regularny, e = 45")
print("   niebieskie sąsiedztwo: 12 wierzchołków, krawędzi 45 - 5*5 =", 45-25, "; minimum e(3,5,12) = 20 -> luz", 45-25-20)
# (5,5) na n=49: R(4,5)=25 -> 24-regularny; tozsamosc: a + a' = C(24,2) - d(n-2d)/2
n, d = 49, 24
s = (2*(d*(d-1)//2) - d*(n-2*d))//2
print("(5,5), n=49: 24-regularny, średnio e(N_r)+e'(N_b) =", s, "; maksimum 2*E(4,5,24) =", 2*132, "-> luz", 2*132-s)
# (3,7) na n=23, 6-regularny
print("(3,7), n=23: 6-regularny e = 69; niebieskie sąsiedztwo 16 wierzch., krawędzi 69-36 =", 69-36, "; e(3,6,16) = 32 -> luz", 69-36-32)
# (4,5) na n=25..29 i (5,5) na n=43: wymagana średnia suma krawędzi
for n in range(43,50):
    d=(n-1)//2; b=n-1-d
    print(f"(5,5), n={n}, d={d}: wymagane e(N_r)+e'(N_b) = {(b*(b-1)-d*(n-2*d))/2}")
