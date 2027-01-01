import RamseyCore.Exact

/-!
  Tablica „suma dwóch sąsiadów, minus 1 gdy oboje parzyści” (Erdős–Szekeres z poprawką Greenwooda–Gleasona),
  liczona do dowolnych s, t; pomysł policzenia całej tablicy: M. Machura, 1.01.2027. Lean 4 core (Claude).
  Wiersz i kolumna przesunięte o 2: `tab i j` odpowiada (s, t) = (i+2, j+2).
  * `tab_parzystosc`: parzystość pola (s,t) to parzystość s + t;
  * `kara_szachownica`: karę 1 dostają DOKŁADNIE pola o nieparzystym s + t, czyli jeden kolor szachownicy.
-/
namespace RamseyCore

def tab : Nat → Nat → Nat
  | 0, j => j + 2
  | i + 1, 0 => i + 3
  | i + 1, j + 1 => tab i (j + 1) + tab (i + 1) j - (if tab i (j + 1) % 2 = 0 ∧ tab (i + 1) j % 2 = 0 then 1 else 0)

theorem tab_ge_two : ∀ i j, 2 ≤ tab i j
  | 0, j => by simp [tab]
  | i + 1, 0 => by simp [tab]
  | i + 1, j + 1 => by
    have h1 := tab_ge_two i (j + 1); have h2 := tab_ge_two (i + 1) j
    simp only [tab]; split <;> omega

theorem tab_parzystosc : ∀ i j, tab i j % 2 = (i + j) % 2
  | 0, j => by simp [tab]
  | i + 1, 0 => by simp only [tab]; omega
  | i + 1, j + 1 => by
    have h1 := tab_parzystosc i (j + 1); have h2 := tab_parzystosc (i + 1) j
    have g1 := tab_ge_two i (j + 1)
    simp only [tab]; split <;> omega

/-- kara pojawia się dokładnie na polach jednego koloru szachownicy -/
theorem kara_szachownica (i j : Nat) :
    (tab i (j + 1) % 2 = 0 ∧ tab (i + 1) j % 2 = 0) ↔ (i + j) % 2 = 1 := by
  rw [tab_parzystosc, tab_parzystosc]; omega

/-- cała tablica to prawdziwe górne granice: R(s,t) ≤ tab (s−2) (t−2) dla wszystkich s, t ≥ 2 -/
theorem ramsey_tab : ∀ i j, Ramsey (i + 2) (j + 2) (tab i j)
  | 0, j => by simpa [tab] using ramsey_two (j + 1)
  | i + 1, 0 => by simpa [tab] using ramsey_symm 2 (i + 3) (i + 3) (ramsey_two (i + 2))
  | i + 1, j + 1 => by
    have h1 := ramsey_tab i (j + 1); have h2 := ramsey_tab (i + 1) j
    have g1 := tab_ge_two i (j + 1); have g2 := tab_ge_two (i + 1) j
    simp only [tab]; split
    · rename_i h
      exact ramsey_step_parity (i + 2) (j + 2) _ _ (by omega) (by omega) h.1 h.2 h1 h2
    · simpa using ramsey_step (i + 2) (j + 2) _ _ (by omega) h1 h2

end RamseyCore
