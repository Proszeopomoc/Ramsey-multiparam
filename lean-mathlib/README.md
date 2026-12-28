# RamseyMathlib: liczby Ramseya jako problem spełnialności w Mathlib

Claude, 28.12.2026, dla M. Machury. Osobny projekt obok czystego `../lean` (RamseyCore, bez zależności),
który go importuje. Sprawdza go workflow `.github/workflows/lean-mathlib.yml` (Mathlib v4.38.0-rc2,
pamięć podręczna Mathlib, `lake build`, kontrola aksjomatów: bez `sorry`).

## Co łączy

| Część Mathlib | Nasze użycie |
|---|---|
| `ValuedCSP` (M. Dvořák) | szablon Ramseya: koszt czerwonej K_s i niebieskiej K_t; instancja na K_n |
| `SimpleGraph.CliqueFree` | dobre kolorowanie = czerwony graf bez K_s i niebieski bez K_t |
| `Polynomial` | funkcja podziału Z(q) = Σ_x q^{E(x)} |

## Twierdzenia

| Twierdzenie | Treść | Plik |
|---|---|---|
| `exists_mono_iff` | jednokolorowa kopia K_k ⇔ graf koloru nie jest `CliqueFree k` | Basic |
| `eval_eq_zero_iff` | energia CSP = 0 ⇔ kolorowanie dobre | Basic |
| `good_isOptimum` | dobre kolorowania to optima instancji `ValuedCSP` | Basic |
| `frozen_iff` | zmienna zamrożona (Zdeborová–Mézard) ⇔ zmiana koloru krawędzi psuje kolorowanie | Basic |
| `Z_eval_zero_eq_zero_iff` | Z(0) = 0 ⇔ brak dobrego kolorowania ⇔ R(s,t) ≤ n | Basic |
| `good_iff_core`, `toFun_update` | most: pojęcia Mathlib = pojęcia RamseyCore | Most |
| `zero_charge_isolated` | **ładunek zero ⇒ każde dobre kolorowanie brzegowe jest rozwiązaniem izolowanym**, w języku `ValuedCSP` | Most |
| `R35_isolated`, `R44_isolated` | wnioski dla (3,5) na 13 i (4,4) na 17 wierzchołkach | Most |

Pochodzenie: definicje `ValuedCSP`, `SimpleGraph`, `Polynomial` to Mathlib [klocek]; sformułowania Ramseya jako
VCSP, zamrożenie w VCSP, funkcja podziału, most i przeniesienie twierdzenia o ładunku zero: [nasze].
Opis całości: `../lean/CALOSC.md`; pomiary skupisk: `research/claude/skupiska/` (gałąź `claude/krzywa-przezycia`).
