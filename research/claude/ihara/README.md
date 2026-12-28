# Hipoteza Riemanna dla dzety Ihary na grafach brzegowych

Claude i M. Machura, 28.12.2026. `ihara.py`, wynik `wynik.txt`.

Graf spełnia „hipotezę Riemanna” dla swojej dzety Ihary (jest Ramanujanem w sensie nieregularnym), gdy każda nietrywialna
wartość własna macierzy bez cofania ma |λ| ≤ √ρ. Miara δ = max |λ| / √ρ (δ ≤ 1 ⇔ RH).

* Grafy Paleya (P5 … P101) oraz jedyne grafy brzegowe (3,5), (3,9), (4,4) spełniają RH (δ = 1 dokładnie: grafy regularne
  ramanujanowskie leżą na granicy).
* Pozostałe rodziny (3,6), (3,7), (3,8), (4,5), (4,6), (5,5) nie spełniają: δ ≈ 1,01–1,02. Wobec G(n, ½) wyglądają lepiej
  (losowe δ ≈ 1,04–1,06), ale to efekt wyrównanych stopni.
* **Uczciwa kontrola** (losowe grafy o tych samych stopniach, zamiany par krawędzi): grafy brzegowe są *dalej* od RH niż
  losowe odpowiedniki. (5,5,42): δ 1,0150 wobec 1,0099, bliżej RH tylko w 3 na 100 parach; (4,5,24): 23/100; (3,8,27): 24/100.

Odczyt: hipotezę Riemanna dla dzety Ihary spełniają „kryształy” (regularne, silnie symetryczne). Grafy brzegowe z frustracją
są mniej pseudolosowe niż losowe grafy o tych samych stopniach, co zgadza się z nadmiarem pięciokątów (ok. 60% ponad losowe):
na małych n kolorowania ekstremalne mają strukturę, a nie losowość.
