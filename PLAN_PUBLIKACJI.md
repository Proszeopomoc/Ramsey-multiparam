# Plan publikacji — co da się ogłosić, a czego nie

## Czego NIE da się zrobić

**Przeniesienie dowodu Angeltveita i McKaya do Lean 4 to nie jest projekt na tę skalę.**
Ich dowód opiera się na 80 latach czasu procesora: katalog 352 366 grafów, przeszukiwania
SAT na 12 milionach sklejeń, długa analiza przypadków. Sformalizowanie tego wymagałoby
certyfikowania całej tej rachuby w jądrze. Technicznie jest to możliwe — tak zrobiono
z problemem trójek pitagorejskich, używając certyfikatów DRAT — ale to wieloletni projekt
dla zespołu, nie coś, co domkniemy sami.

## Co da się ogłosić uczciwie, dziś

Krótka nota, trzy stwierdzenia, każde sprawdzalne:

**1. Pierwsza sformalizowana górna granica dla R(5,5).**
`R(5,5) ≤ 57`, sprawdzone przez jądro Lean 4, bez Mathlib, bezwarunkowo, od zera.
Zbudowane z: R(3,5) = 14, wzoru Goodmana, lejka, ogólnego lematu sztywności
(`rigid_45_gen`) i całkowitości. Nie znaleźliśmy żadnej wcześniejszej sformalizowanej
górnej granicy dla R(5,5); Kejriwal (arXiv:2612.04412, grudzień 2026) podaje granice
górne tylko do s = 4.

**2. Cay(5,5) = 41.**
Największy rząd niosący kolorowanie Cayleya bez jednokolorowego K5.
Świadek: cyrkulant na 41 punktach, sprawdzony przez jądro (`Circ41.lean`).
Nieistnienie: wszystkie grupy rzędu 42, 43, 44 i 45, wyczerpująco
(37,7 mln kolorowań przy 42; przy 44 z odcinaniem gałęzi), plus R(5,5) ≤ 46.
Przy 43, z twierdzenia Turnera, mocniej: żadnego grafu wierzchołkowo przechodniego.
Konsekwencja: **luka symetrii γ(5,5) = 1 jest jedyną niezerową w całej tabeli
znanych wartości** — (5,5) jest pierwszym miejscem, gdzie symetria nie wystarcza.

**3. Lokalizacja przeszkody: RT(d, K₄, 5).**
Wszystko sprowadza się do jednej liczby Ramseya–Turána. Pokazujemy, że cztery
naturalne argumenty lokalne (stopnie, minimalne otoczenia, Goodman z Cauchym–Schwarzem,
podział na pudełka) nie biją pułapu 13d/2, bo prawdziwa przeszkoda jest globalna.
Podajemy zmierzoną lukę: 156 wobec 129 przy d = 24.

## Czego nie wolno napisać

- że dowodzimy czegokolwiek o wartości R(5,5) — nie dowodzimy;
- że nasze 57 jest konkurencją dla 46 — nie jest, jest znacznie słabsze;
- że twierdzenie o bezpiecznych liczbach jest nowe — rdzeń jest u Dobsona i Morrisa;
- że most graf–ciąg jest nasz — to standardowa postać macierzowa problemu Skolema.

## Gdzie to zgłosić

Najuczciwsza forma to **krótki preprint na arXiv (math.CO)** plus repozytorium jako
materiał uzupełniający. Punkt 1 jest techniczną nowością, punkt 2 drobnym, ale
dokładnym wynikiem, punkt 3 jest mapą dla następnych.

Warto też wysłać notatkę do Radziszowskiego (autora przeglądu małych liczb Ramseya)
oraz do Kejriwala, bo nasze prace się uzupełniają: on ma dolne granice w Lean,
my mamy pierwszą górną.
