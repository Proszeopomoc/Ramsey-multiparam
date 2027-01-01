# Przyczyna sklejania w (4,5) (pytanie M. Machury)

A = czerwone sąsiedztwo v, typ (3,5); B = niebieskie, typ (4,4). Szukamy najmniejszego kawałka A, który już nie pasuje do B.

- `klej.py`: pojedyncze pary (próbka 10): kawałek ma 4–6 wierzchołków; każdy z pięciu rodzajów warunków jest potrzebny.
- `wzorce.py`: niebieska czwórka: (4,4,17) NIE dokleja się; (4,4,16), (4,4,15) dokleja się zawsze; (4,4,14), (13), (12) zawsze w sprawdzonej części.
- `wzorce3.py`, `domkniecie16.py`: (4,4,16): wzorce na 5, 6 i 7 wierzchołkach; razem wykluczają wszystkie 313 grafów (3,5,10), czyli stopień 10 przy n = 27.
- `wzorce2.py`: pierwszy przebieg z limitem konfliktów; dla (4,4,16) zastąpiony przez `wzorce3.py`. Dla m = 15 i k = 6 zostały przypadki nierozstrzygnięte.
- Lean: `RamseyCore/Sklejanie17.lean`.
- `domkniecie27.py`: dla n = 27 liczenie zostawia tylko stopień 12+14 z prawie największą liczbą krawędzi: 1904 pary z 1 569 792. Lokalnie 73 sprawdzone, żadna się nie skleja; całość: workflow `sklejanie`, zadania d27. Dla n = 26 zostaje 175 814 par (`wynik_domkniecie26_lokalnie.txt`).
- **Wynik (przebieg 53190808716): wszystkie 1904 pary dla n = 27 sprawdzone, żadna się nie skleja.** Przypadek 27 w (4,5) zamknięty: liczenie + 1904 sklejenia (bez certyfikatów w Lean).
