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
Konsekwencja: luka symetrii γ(5,5) = 1. **Korekta (Claude, 22.12.2026, za §66):** nie jest to jedyna niezerowa
luka — wartość 1 mają też (3,6), (3,7) i (3,8), więc (5,5) nie jest pierwszym miejscem, gdzie symetria nie wystarcza.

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

## Ocena kroku 3: czy mamy szansę zejść z 57 na 43

Policzone w `results/krok3_ocena.txt`. Odpowiedź jest twarda i trzeba ją znać.

**Ile trzeba urwać z pułapu E(d) na krawędzie kolorowania (4,5):**

| E(d) | sito daje | ile trzeba urwać |
|---|---|---|
| 13d/2 | 58 | poziom 0, w Lean |
| 13d/2 − 1 (d parzyste, 3∤d) | **57** | poziom 2, w Lean |
| 0,93 · 13d/2 | 54 | 7% |
| 0,85 · 13d/2 | 50 | 15% |
| 0,83 · 13d/2 | 49 | 17% |
| 0,80 · 13d/2 | 47 | 20% |

**Najważniejsze, i to zmienia obraz:** prawdziwa wartość przy d = 24 to 129, czyli
0,827 · 13d/2. Podstawiając ją do tabeli, dostajemy **49, a nie 43**.

Czyli **nawet doskonały lemat o RT(d, K₄, 5) nie zejdzie naszym sitem do 43.**
Zejdzie do około 49. Dorównanie opublikowanemu 46 wymagałoby dodatkowo zaostrzenia
samego sita — ich tożsamość „nadmiaru” jest mocniejsza niż nasz budżet na wierzchołek —
a zejście poniżej 46 jest otwarte dla wszystkich, łącznie z McKayem.

**Wykonalność kroku 3.** Potrzebna jest dokładna albo prawie dokładna wartość liczby
Ramseya–Turána RT(d, K₄, 5) dla d około 21–28, udowodniona bez katalogu. Przypadek
d = 24 jest kluczowy, a jego prawdziwa wartość 129 jest znana **tylko z katalogu**.
Asymptotyka Szemerédiego i Bollobása–Erdősa tu nie działa, a dokładnych małych wartości
RT(d, K₄, 5) nie znaleźliśmy w sprawdzonej literaturze.

Uczciwa ocena: to **problem badawczy tej samej klasy trudności co sama granica Ramseya**.
To nie jest kwestia większych obliczeń — dowodzilibyśmy czegoś, czego nikt nie udowodnił.
Szansa powodzenia u nas: niska.

**Co jest realne.** Poziom 3, czyli tożsamości K4 w Lean, daje **54**. Praca ograniczona,
wynik pewny, i to jest uczciwy następny kamień milowy: 57 → 54, czyli trzy punkty.
Dalej: 54 → 49 wymaga dokładnych wartości RT, 49 → 46 wymaga mocniejszego sita,
a 46 → 43 jest otwarte dla wszystkich.

## Gdzie to zgłosić

Najuczciwsza forma to **krótki preprint na arXiv (math.CO)** plus repozytorium jako
materiał uzupełniający. Punkt 1 jest techniczną nowością, punkt 2 drobnym, ale
dokładnym wynikiem, punkt 3 jest mapą dla następnych.

Warto też wysłać notatkę do Radziszowskiego (autora przeglądu małych liczb Ramseya)
oraz do Kejriwala, bo nasze prace się uzupełniają: on ma dolne granice w Lean,
my mamy pierwszą górną.
