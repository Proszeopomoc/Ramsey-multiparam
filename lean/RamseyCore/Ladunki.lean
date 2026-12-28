/-
  Ładunki (Claude, 28.12.2026), Lean 4 core, bez Mathlib. Punkt L6 z BLUEPRINT_SKLEJANIE.md.
  Czysta algebra: każda funkcja F na ℕ×ℕ z brzegiem 1, spełniająca
      F (a+1) (b+1) = F a (b+1) + F (a+1) b − c a b,
  jest równa „pierwszemu członowi” W (wagi Pascala, W a b = C(a+b, a)) minus „drugiemu członowi” Q c,
  czyli ładunkom rozprowadzonym po ścieżkach.
  Odczyt dla liczb Ramseya: F a b = R(a+1, b+1), a c a b to ładunek liczby R(a+2, b+2).
  Dla (5,5): F 4 4 = 70 − Σ wag · ładunków, a przy znanych ładunkach mniejszych liczb F 4 4 = 50 − c 3 3.
-/
namespace RamseyCore

/-- pierwszy człon: wagi Pascala, W a b = C(a+b, a) -/
def W : Nat → Nat → Int
  | 0, _ => 1
  | _ + 1, 0 => 1
  | a + 1, b + 1 => W a (b + 1) + W (a + 1) b

/-- drugi człon: ładunki c rozprowadzone tą samą rekurencją -/
def Q (c : Nat → Nat → Int) : Nat → Nat → Int
  | 0, _ => 0
  | _ + 1, 0 => 0
  | a + 1, b + 1 => Q c a (b + 1) + Q c (a + 1) b + c a b

/-- tożsamość ładunków: F = W − Q c -/
theorem charge_identity (F c : Nat → Nat → Int)
    (h0 : ∀ b, F 0 b = 1) (h1 : ∀ a, F a 0 = 1)
    (hrec : ∀ a b, F (a + 1) (b + 1) = F a (b + 1) + F (a + 1) b - c a b) :
    ∀ a b, F a b = W a b - Q c a b := by
  intro a
  induction a with
  | zero => intro b; simp [h0, W, Q]
  | succ a iha =>
    intro b
    induction b with
    | zero => simp [h1, W, Q]
    | succ b ihb =>
      rw [hrec, iha (b + 1), ihb]
      simp only [W, Q]
      omega

/-- sprawdzenie pierwszego członu dla (5,5): C(8,4) = 70 -/
theorem W44 : W 4 4 = 70 := by simp [W]

/-- (5,5) w pełnej postaci: R(5,5) = 70 − Σ_{i,j<4} C((3−i)+(3−j), 3−i) · ładunek(i+2, j+2) -/
theorem R55_charge_form (F c : Nat → Nat → Int)
    (h0 : ∀ b, F 0 b = 1) (h1 : ∀ a, F a 0 = 1)
    (hrec : ∀ a b, F (a + 1) (b + 1) = F a (b + 1) + F (a + 1) b - c a b) :
    F 4 4 = 70 - (20 * c 0 0 + 10 * c 0 1 + 4 * c 0 2 + 1 * c 0 3 + 10 * c 1 0 + 6 * c 1 1 + 3 * c 1 2
      + 1 * c 1 3 + 4 * c 2 0 + 3 * c 2 1 + 2 * c 2 2 + 1 * c 2 3 + 1 * c 3 0 + 1 * c 3 1
      + 1 * c 3 2 + 1 * c 3 3) := by
  rw [charge_identity F c h0 h1 hrec 4 4]
  simp only [W, Q]
  omega

/-- „70 − 6 − 14 − c”: przy ładunkach mniejszych liczb Ramseya
    (R(2,t): 0; R(3,3): 0; R(3,4) = R(4,3): 1; R(3,5) = R(5,3): 0; R(4,4): 0; R(4,5) = R(5,4): 7)
    zostaje jedna niewiadoma: ładunek samej (5,5) -/
theorem R55_one_unknown (F c : Nat → Nat → Int)
    (h0 : ∀ b, F 0 b = 1) (h1 : ∀ a, F a 0 = 1)
    (hrec : ∀ a b, F (a + 1) (b + 1) = F a (b + 1) + F (a + 1) b - c a b)
    (hc0 : ∀ j, c 0 j = 0) (hc0' : ∀ i, c i 0 = 0)
    (h11 : c 1 1 = 0) (h12 : c 1 2 = 1) (h21 : c 2 1 = 1) (h13 : c 1 3 = 0) (h31 : c 3 1 = 0)
    (h22 : c 2 2 = 0) (h23 : c 2 3 = 7) (h32 : c 3 2 = 7) :
    F 4 4 = 70 - 6 - 14 - c 3 3 := by
  rw [R55_charge_form F c h0 h1 hrec, hc0 0, hc0 1, hc0 2, hc0 3, hc0' 1, hc0' 2, hc0' 3,
    h11, h12, h21, h13, h31, h22, h23, h32]
  omega

end RamseyCore
