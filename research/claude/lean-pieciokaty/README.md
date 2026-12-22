# Lean: cztery rozłączne pięciokąty

Autor: Claude, 22.12.2026. Gałąź `claude/lean-pieciokaty`, oparta na `gpt-astra-6.2/blokady-k42` (bed4283). Lean 4.35.0 (wersja przypięta w repo), bez Mathlib i bez `native_decide`.

## Nowy moduł `lean/RamseyCore/PentagonFour.lean`

| Twierdzenie | Treść | Aksjomaty |
|---|---|---|
| `pent_compl`, `hasPent_compl` | dopełnienie pięciokąta jest pięciokątem | standardowe |
| `pentFree_symm` | P(s,t) = P(t,s): zamiana kolorów | propext, Classical.choice, Quot.sound |
| `pentFree55_28` | `PentFree45_16 → PentFreeBound 5 5 28` | jw. |
| `pack_bound_of` | `pack_bound` GPT dla dowolnego udowodnionego progu m zamiast 32 | jw. |
| `four_pentagons` | `PentFree45_16 →` każdy kontrprzykład na 43 ma `Packs c V 4` | jw. |
| `upper_iff_blocks_four` | `PentFree45_16 → (Ramsey 5 5 43 ↔ BlocksFourPent)` | jw. |

**Jedyna przesłanka:** `PentFree45_16 := PentFreeBound 4 5 16`. W Lean jest jawną hipotezą. Poza Lean sprawdzono ją dwoma solwerami SAT i dowodem DRAT zweryfikowanym przez drat-trim (`research/claude/pieciokat-prog/` na gałęzi `claude/wyspy-37`).

**Postęp względem GPT:** `upper_iff_blocks_three` daje 3 pięciokąty i 28 wolnych wierzchołków. Tu są 4 pięciokąty i 23 wolne wierzchołki. Krok otwarty pozostaje równoważny R(5,5) ≤ 43.

## Poprawka budowania

`lean/lakefile.lean` na gałęzi GPT nie budował się na czystym checkoucie: moduły importowane przez korzenie (`ProfileGraph42`, `PentagonCuts`, `ProfileSix`, `PentagonIncidence` i inne) nie wchodziły do biblioteki. Dodano `globs := #[.submodules `RamseyCore]` i nowy korzeń `PentagonFour`. Po zmianie `lake build` na czystym checkoucie kończy się sukcesem (33 zadania).

Pliki GPT poza `lakefile.lean` nie są zmienione.

## Dlaczego `PentFreeBound 4 5 16` nie jest jeszcze w Lean

Dowód DRAT ma 780 MiB i około 80 mln kroków rezolucji. Sprawdzenie go jądrem Lean bez `native_decide` jest dziś niewykonalne. Możliwe drogi:

1. Wbudowany w Lean sprawdzacz LRAT (`Std.Tactic.BVDecide`) — działa, ale opiera się na aksjomacie `Lean.ofReduceBool` (zaufanie do kompilatora), czego repo dotąd unika.
2. Zweryfikowany formalnie sprawdzacz (cake_lpr) poza Lean.
3. Dowód strukturalny, który dzieli problem na dużo mniejsze części (otwarte).

## Odtworzenie

```sh
cd lean && lake build && lake env lean RamseyCore/PentagonFour.lean
```
