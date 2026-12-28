import RamseyCore.Exact
import RamseyCore.R55Lower
import RamseyCore.Ladunki
import RamseyCore.Sklejanie
import RamseyCore.PentagonFour

/-!
  Całość (Claude, 28.12.2026), Lean 4 core, bez Mathlib. Opis: lean/CALOSC.md.

  Łączy w jeden ciąg:
  * klocki znane od dawna (rekurencja Erdősa–Szekeresa, R(3,4)=9, R(3,5)=14, R(4,4)=18,
    kolorowanie Exoo na 42 wierzchołkach),
  * tożsamość ładunków (`Ladunki.lean`),
  * redukcję do czterech pięciokątów (`PentagonFour.lean` na klockach GPT z `PentagonPacking.lean`).

  Wynik: ładunek c(5,5) = 50 − R(5,5) leży w [0, 7] (warunkowo: R(4,5) ≤ 25),
  a każda konkretna wartość ładunku jest równoważna jednemu zdaniu o kolorowaniach:
  c = 7 ⇔ Ramsey 5 5 43 ⇔ BlocksFourPent; c = 4 ⇔ ¬ Ramsey 5 5 45 (przy R(5,5) ≤ 46).
  Wzór sam nie wybiera c: wybrać c to rozstrzygnąć R(5,5).

  Hipotezy są jawnymi argumentami twierdzeń, nie aksjomatami:
  * `h45 : Ramsey 4 5 25`: McKay–Radziszowski 1995, sformalizowane w HOL4 (Gauthier–Brown 2024),
  * `h46 : Ramsey 5 5 46`: Angeltveit–McKay 2024 (komputerowo, bez formalizacji),
  * `hp : PentFree45_16`: sprawdzone SAT-em z certyfikatem DRAT (research/claude/pieciokat-prog/).
-/

namespace RamseyCore

/-- `Rval s t r`: r jest dokładną wartością R(s,t). -/
def Rval (s t r : Nat) : Prop := Ramsey s t r ∧ ¬ Ramsey s t (r - 1)

theorem ramsey_mono {s t m m' : Nat} (h : Ramsey s t m) (hm : m ≤ m') : Ramsey s t m' := by
  intro red hs V hV hl
  exact h red hs V hV (by omega)

/-- dokładna wartość jest nie większa niż każda górna granica -/
theorem rval_le {s t r m : Nat} (hr : Rval s t r) (h : Ramsey s t m) : r ≤ m := by
  apply Classical.byContradiction
  intro hlt
  exact hr.2 (ramsey_mono h (by omega))

/-- i większa niż każda dolna granica -/
theorem rval_gt {s t r m : Nat} (hr : Rval s t r) (h : ¬ Ramsey s t m) : m < r := by
  apply Classical.byContradiction
  intro hge
  exact h (ramsey_mono hr.1 (by omega))

/-- dokładna wartość jest jedna -/
theorem rval_unique {s t r r' : Nat} (h : Rval s t r) (h' : Rval s t r') : r = r' := by
  have := rval_le h h'.1
  have := rval_le h' h.1
  omega

/-! ### Klocki: rekurencja na znanych wartościach -/

/-- bezwarunkowo: R(4,5) ≤ R(3,5) + R(4,4) = 32 -/
theorem R45_le_32 : Ramsey 4 5 32 :=
  ramsey_step 3 4 14 18 (by omega) R35_eq_14.1 R44_eq_18.1

/-- z R(4,5) ≤ 25: R(5,5) ≤ 25 + 25 = 50, czyli ładunek c(5,5) ≥ 0 -/
theorem R55_le_50 (h45 : Ramsey 4 5 25) : Ramsey 5 5 50 :=
  ramsey_step 4 4 25 25 (by omega) h45 (ramsey_symm _ _ _ h45)

/-- okno: 43 ≤ R(5,5) ≤ 50 -/
theorem R55_window (h45 : Ramsey 4 5 25) {r : Nat} (hr : Rval 5 5 r) : 43 ≤ r ∧ r ≤ 50 :=
  ⟨rval_gt hr R55_not_42, rval_le hr (R55_le_50 h45)⟩

/-! ### Ładunek c(5,5) = R(4,5) + R(5,4) − R(5,5) = 50 − R(5,5) -/

theorem charge_range (h45 : Ramsey 4 5 25) {r : Nat} (hr : Rval 5 5 r) :
    0 ≤ (50 : Int) - r ∧ (50 : Int) - r ≤ 7 := by
  have := R55_window h45 hr
  omega

/-- z granicą Angeltveita–McKaya: 4 ≤ c ≤ 7 -/
theorem charge_range_AM (h46 : Ramsey 5 5 46) {r : Nat} (hr : Rval 5 5 r) :
    4 ≤ (50 : Int) - r ∧ (50 : Int) - r ≤ 7 := by
  have := rval_gt hr R55_not_42
  have := rval_le hr h46
  omega

/-- c = 7 dokładnie wtedy, gdy każde kolorowanie 43 wierzchołków ma jednokolorowe K5 -/
theorem charge_seven_iff {r : Nat} (hr : Rval 5 5 r) :
    (50 : Int) - r = 7 ↔ Ramsey 5 5 43 := by
  have hlo := rval_gt hr R55_not_42
  constructor
  · intro h
    exact ramsey_mono hr.1 (by omega)
  · intro h
    have := rval_le hr h
    omega

/-- c = 4 dokładnie wtedy, gdy istnieje kolorowanie 45 wierzchołków bez jednokolorowego K5 -/
theorem charge_four_iff (h46 : Ramsey 5 5 46) {r : Nat} (hr : Rval 5 5 r) :
    (50 : Int) - r = 4 ↔ ¬ Ramsey 5 5 45 := by
  have hhi := rval_le hr h46
  constructor
  · intro h h45'
    have := rval_le hr h45'
    omega
  · intro h
    have := rval_gt hr h
    omega

/-- połączenie z redukcją pięciokątów: c = 7 ⇔ każde 43-kolorowanie z 4 rozłącznymi
    pięciokątami ma jednokolorowe K5 -/
theorem charge_seven_iff_pentagons (hp : CoreCover43.PentFree45_16) {r : Nat} (hr : Rval 5 5 r) :
    (50 : Int) - r = 7 ↔ CoreCover43.BlocksFourPent :=
  (charge_seven_iff hr).trans (CoreCover43.upper_iff_blocks_four hp)

/-- most do `Ladunki.lean`: jeśli funkcja F spełnia rekurencję z ładunkami mniejszych liczb,
    a ładunek (5,5) wpisać jako 50 − r, to F 4 4 = r -/
theorem charge_form_gives_R55 (F c : Nat → Nat → Int) (r : Nat)
    (h0 : ∀ b, F 0 b = 1) (h1 : ∀ a, F a 0 = 1)
    (hrec : ∀ a b, F (a + 1) (b + 1) = F a (b + 1) + F (a + 1) b - c a b)
    (hc0 : ∀ j, c 0 j = 0) (hc0' : ∀ i, c i 0 = 0)
    (h11 : c 1 1 = 0) (h12 : c 1 2 = 1) (h21 : c 2 1 = 1) (h13 : c 1 3 = 0) (h31 : c 3 1 = 0)
    (h22 : c 2 2 = 0) (h23 : c 2 3 = 7) (h32 : c 3 2 = 7) (h33 : c 3 3 = 50 - r) :
    F 4 4 = r := by
  rw [R55_one_unknown F c h0 h1 hrec hc0 hc0' h11 h12 h21 h13 h31 h22 h23 h32, h33]
  omega

end RamseyCore
