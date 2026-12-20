# Podsumowanie — co mamy, gdzie i jak się łączy

Stan na 20 grudnia 2026. 12 plików Lean, 14 twierdzeń w dzienniku weryfikacji,
72 pliki wyników, 76 skryptów, 68 commitów.

---

## 1. Twierdzenia sprawdzone przez jądro Lean (rdzeń, bez Mathlib)

| Co | Plik | Czy pierwsze |
|---|---|---|
| R(3,3)=6, R(3,4)=9, R(3,5)=14, R(4,4)=18 | `Exact.lean` | nie (Kejriwal 2026) |
| R(5,5) > 42 (graf Exoo) | `Exoo42.lean`, `R55Lower.lean` | nie (kilka prac 2026) |
| **R(5,5) ≤ 58 i ≤ 57** | `Sieve.lean`, `Sieve57.lean` | **nie znaleziono odpowiednika** |
| R(5,5) > 41 cyrkulantem | `Circ41.lean` | świadek dla Cay(5,5)=41 |
| Dzielniki 2q dla q pierwszego | `SafePrime.lean` | rdzeń znany (Dobson–Morris) |
| Wzór Goodmana, lejek, parzystość, rekurencja | `Goodman`, `Recursion`, `Parity` | klasyka |
| Most graf → ciąg (spacery) | `Walks.lean` | klasyka |

Aksjomaty: tylko `propext`, `Quot.sound`, `Classical.choice`.

## 2. Wyniki obliczeniowe, sprawdzone na danych

- **Cay(5,5) = 41** — największy rząd niosący kolorowanie Cayleya.
  Nieistnienie przy 42, 43, 44, 45: wszystkie grupy każdego rzędu, wyczerpująco.
  Przy 43 mocniej: z twierdzenia Turnera **żadnego grafu wierzchołkowo przechodniego**.
- **Luka symetrii γ(5,5) = 1** — jedyna niezerowa w całej tabeli znanych wartości.
- Sito liczbowe: R(4,5) ≤ 29, R(5,5) ≤ 54 (tożsamości K4, jeszcze nie w Lean).
- Reszty mod p odtwarzają rekordy dla R(3,5), R(4,4), R(6,6)=101, R(8,8)=281,
  ale nie dla R(5,5) — zatrzymują się na 37.

## 3. Co sprawdziliśmy i nie działa (wyniki negatywne)

| Pomysł | Wynik |
|---|---|
| orbity, pierścienie, obwody od środka | tylko małe grafy symetryczne |
| kule o sztywnych odstępach, sympleks | geometria nie niesie informacji |
| bryły foremne, sklejanie klocków | najlepsze (5,5) z bryły: 26 punktów |
| siatki 3D | najlepsze: płaska 6×6, 36 punktów |
| bramka modularna z ciągów | żadna klasa reszt nie ginie |
| systemy 60, 30, 12, 3, 2 | zapis nie zmienia całkowitości |
| nierówności spektralne | słabsze od liczenia, które mamy |
| ścieżki i kwadraty | nic poniżej n = 4000 |
| podział na 8 i 16 pudełek | gorszy niż na 2 |
| most do problemu Skolema | zamknięty opublikowanym twierdzeniem |

## 4. Jak to wszystko się łączy

Jedna liczba spina całość. Niech **C** = największe kolorowanie (4,5), jakie umiemy
udowodnić. Wtedy **R(5,5) ≤ 1 + 2C**:

| C | 28 (dziś) | 26 | 24 (prawda) | 22 | 21 |
|---|---|---|---|---|---|
| R(5,5) ≤ | 57 | 53 | 49 | 45 | 43 |

Wszystkie nasze gałęzie schodzą się tutaj:
- podział na pudełka pokazuje, że **jeden wierzchołek jest optymalny** i daje 1 + 2C;
- sito liczące obniża C przez tożsamości K4;
- splot i Fourier tłumaczą, **dlaczego** obraz spektralny i liczący to ten sam obraz;
- bezpieczne liczby pierwsze mówią, **które rzędy** mogą nieść konstrukcje symetryczne;
- wyczerpujące przeszukania pokazują, że przy 43–45 **symetrii już nie ma**.

## 5. Następne kroki, w kolejności wartości

1. **Tożsamości K4 w Lean** → R(5,5) ≤ 54. Praca ograniczona, wynik pewny.
2. **Automorfizm rzędu 21 przy n = 43** → 10¹³ przypadków, wykonalne z odcinaniem.
3. Programowanie półokreślone / algebry flagowe — jedyna metoda bijąca liczenie.

## 6. Czego to nie jest

To nie jest dowód, że R(5,5) = 43, i nie zbliża się do niego. Zamknięte rodziny
pokrywają znikomy ułamek z około 10²¹⁹ grafów przy 43 punktach. Wartość tej pracy
leży w tym, że **mówi, gdzie nie ma czego szukać**, i to z dowodem.
