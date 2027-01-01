# Przyczyna sklejania w (4,5) (pytanie M. Machury)

A = czerwone sąsiedztwo v, typ (3,5); B = niebieskie, typ (4,4). Szukamy najmniejszego kawałka A, który już nie pasuje do B.

- `klej.py`: pojedyncze pary (próbka 10): kawałek ma 4–6 wierzchołków; każdy z pięciu rodzajów warunków jest potrzebny.
- `wzorce.py`: niebieska czwórka: (4,4,17) NIE dokleja się; (4,4,16), (4,4,15) dokleja się zawsze; (4,4,14), (13), (12) zawsze w sprawdzonej części.
- `wzorce3.py`, `domkniecie16.py`: (4,4,16): wzorce na 5, 6 i 7 wierzchołkach; razem wykluczają wszystkie 313 grafów (3,5,10), czyli stopień 10 przy n = 27.
- `wzorce2.py`: pierwszy przebieg z limitem konfliktów; dla (4,4,16) zastąpiony przez `wzorce3.py`. Dla m = 15 i k = 6 zostały przypadki nierozstrzygnięte.
- Lean: `RamseyCore/Sklejanie17.lean`.
