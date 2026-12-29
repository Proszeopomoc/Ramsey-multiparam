# Które sondy mierzą to samo? (Claude, 29.12.2026), `rownowaznosci.py`, wynik `wynik.txt`

Wartości na brzegach 8 rodzin ((3,5)…(3,9), (4,4), (4,5), (5,5)) z wcześniejszych przebiegów; korelacje rang Spearmana.
Osiem punktów to mało: grupy są eksploracyjne, tożsamości niżej są dokładne.

## Tożsamości dokładne (z definicji lub prostego twierdzenia)
1. Rozrzut ładunków lokalnych q ≡ rozrzut stopni (q_v = deg_cz(v) − stała). Sprawdzone liczbowo.
2. Namagnesowanie M ≡ liczba czerwonych krawędzi (M = 2e_cz/n − stała).
3. Dokładne krzyżowania poziomów przy obrocie kolorów ⇔ A_cz i A_nb komutują ⇔ graf regularny (A komutuje z J tylko dla
   grafów regularnych).
4. Graf izomorficzny z dopełnieniem ⇒ efekt piezo d = 0. (Zmierzone dodatkowo: d ≈ M, korelacja 0.96.)
5. Ładunek zero ⇒ regularność (twierdzenie w Lean) ⇒ q_v = 0, M = 0 dla (k,k), dokładne krzyżowania.
6. Przechodniość wierzchołkowa ⇒ regularność. Kryształy brzegowe są przechodnie, więc wszystkie powyższe przyjmują u nich
   wartości „krystaliczne” z konieczności.

## Rozkład na składowe główne (12 sond z pełnymi danymi)
- **PC1 = 67% wariancji: oś kryształ ↔ szkło.** Wartości: (4,4) +4.30, (3,5) +3.45, (3,9) +2.80 | (3,6) −0.95, (3,8) −1.57,
  (3,7) −1.66, (5,5) −3.02, (4,5) −3.35. Jeden parametr porządku opisuje większość tego, co mierzyły wszystkie sondy.
- PC2 = 13%: lokalizacja (IPR) i krawędzie miękkie; **(5,5) skrajne (−2.36)**: najmniej miękkich krawędzi i najbardziej
  rozciągnięte fale wśród szkieł.
- PC3 = 10%: sztywność λ2 i energia atomu; oddziela rodziny z s ≥ 4 ((4,4), (4,5), (5,5): +1.2…+1.7) od wiersza (3,t).

## Grupy sond (średnie |ρ| w grupie ≥ 0.8)
- **Nieregularność**: różne wartości własne, lawiny, rozrzut stopni (= rozrzut ładunków), sztywność atomów (znak −).
- **Degeneracja i symetria**: log|Aut|, krawędzie miękkie (−), entropia (−).
- **Odporność na rozszerzenie**: energia dołożonego atomu, przeniesienie sygnału (−).
- Osobno: krzyżowania przy obrocie (to regularność, ale zero-jedynkowa), lokalizacja IPR, sztywność λ2.

Wniosek: kilkanaście sond to w większości jedna oś (kryształ/szkło) widziana różnymi przyrządami; niezależnych kierunków jest
trzy. Nie liczymy ich jako osobnych dowodów na podział faz, tylko jako jeden, mierzony wieloma sposobami.
