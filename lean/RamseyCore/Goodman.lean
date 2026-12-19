/-
  Goodman's identity for every symmetric 2-colouring of K_n (Lean 4 core only).

  Counting ordered triples (a,b,c) of distinct vertices:
     #{non-monochromatic ordered triples} = 3 * Σ_a r_a * b_a,
  where r_a, b_a are the red and blue degrees of a.
  Since each triangle gives 6 ordered triples, this is the classical
     #monochromatic triangles = C(n,3) - (1/2) Σ_a r_a b_a.

  Proof: a "mixed angle" at a is an ordered pair (b,c) with ab red and ac blue.
  Summed over the 6 orderings of a triangle, mixed angles give 2 for a
  non-monochromatic triangle and 0 for a monochromatic one; then sums over
  all triples are invariant under permuting the coordinates.
-/
import RamseyCore.Walks
import RamseyCore.Recursion
namespace RamseyCore

/-! ### Finite sums: Fubini and permutations of triple sums -/

theorem sumTo_swap (n m : Nat) (f : Nat → Nat → Int) :
    sumTo n (fun a => sumTo m (fun b => f a b)) = sumTo m (fun b => sumTo n (fun a => f a b)) := by
  induction n with
  | zero =>
    simp only [sumTo]
    induction m with
    | zero => rfl
    | succ m ih => simp [sumTo, ← ih]
  | succ n ih =>
    simp only [sumTo]
    rw [ih, ← sumTo_add]

def T3 (n : Nat) (f : Nat → Nat → Nat → Int) : Int :=
  sumTo n fun a => sumTo n fun b => sumTo n fun c => f a b c

theorem T3_acb (n : Nat) (f : Nat → Nat → Nat → Int) : T3 n (fun a b c => f a c b) = T3 n f := by
  unfold T3; congr 1; funext a; exact sumTo_swap n n (fun b c => f a c b)

theorem T3_bac (n : Nat) (f : Nat → Nat → Nat → Int) : T3 n (fun a b c => f b a c) = T3 n f := by
  unfold T3; exact sumTo_swap n n (fun a b => sumTo n fun c => f b a c)

theorem T3_add (n : Nat) (f g : Nat → Nat → Nat → Int) :
    T3 n (fun a b c => f a b c + g a b c) = T3 n f + T3 n g := by
  unfold T3
  rw [← sumTo_add]; congr 1; funext a
  rw [← sumTo_add]; congr 1; funext b
  rw [← sumTo_add]

theorem T3_smul (n : Nat) (k : Int) (f : Nat → Nat → Nat → Int) :
    T3 n (fun a b c => k * f a b c) = k * T3 n f := by
  unfold T3
  rw [← sumTo_smul]; congr 1; funext a
  rw [← sumTo_smul]; congr 1; funext b
  rw [← sumTo_smul]

/-! ### Mixed angles and non-monochromatic triples -/

def distinct3 (a b c : Nat) : Bool := a != b && a != c && b != c

/-- mixed angle at a: ab red, ac blue -/
def F (red : Nat → Nat → Bool) (a b c : Nat) : Int :=
  if distinct3 a b c && red a b && !red a c then 1 else 0

/-- non-monochromatic ordered triple -/
def M (red : Nat → Nat → Bool) (a b c : Nat) : Int :=
  if distinct3 a b c && !((red a b == red a c) && (red a b == red b c)) then 1 else 0

theorem angles_pointwise (red : Nat → Nat → Bool) (hs : Symm red) (a b c : Nat) :
    F red a b c + F red a c b + F red b a c + F red b c a + F red c a b + F red c b a
      = 2 * M red a b c := by
  unfold F M distinct3
  rw [hs b a, hs c a, hs c b]
  by_cases hab : a = b
  · subst hab; simp
  by_cases hac : a = c
  · subst hac; simp
  by_cases hbc : b = c
  · subst hbc; simp
  have e1 : (a != b) = true := bne_iff_ne.mpr hab
  have e2 : (a != c) = true := bne_iff_ne.mpr hac
  have e3 : (b != c) = true := bne_iff_ne.mpr hbc
  have e4 : (b != a) = true := bne_iff_ne.mpr (fun h => hab h.symm)
  have e5 : (c != a) = true := bne_iff_ne.mpr (fun h => hac h.symm)
  have e6 : (c != b) = true := bne_iff_ne.mpr (fun h => hbc h.symm)
  rw [e1, e2, e3, e4, e5, e6]
  cases red a b <;> cases red a c <;> cases red b c <;> decide

/-- ordered non-monochromatic triples = 3 × (sum of mixed angles) -/
theorem nonmono_eq_angles (n : Nat) (red : Nat → Nat → Bool) (hs : Symm red) :
    T3 n (M red) * 2 = 6 * T3 n (F red) := by
  have h := congrArg (T3 n) (funext fun a => funext fun b => funext fun c =>
    (angles_pointwise red hs a b c).symm)
  -- left: T3 of 2*M ; right: sum of six permuted copies of F
  rw [T3_smul] at h
  simp only [T3_add] at h
  -- each permuted copy has the same total
  have p1 : T3 n (fun a b c => F red a c b) = T3 n (F red) := T3_acb n (F red)
  have p2 : T3 n (fun a b c => F red b a c) = T3 n (F red) := T3_bac n (F red)
  have p3 : T3 n (fun a b c => F red b c a) = T3 n (F red) := by
    rw [show (fun a b c => F red b c a) = (fun a b c => (fun x y z => F red x z y) b a c) from rfl,
      T3_bac n (fun x y z => F red x z y), T3_acb]
  have p4 : T3 n (fun a b c => F red c a b) = T3 n (F red) := by
    rw [show (fun a b c => F red c a b) = (fun a b c => (fun x y z => F red y x z) a c b) from rfl,
      T3_acb n (fun x y z => F red y x z), T3_bac]
  have p5 : T3 n (fun a b c => F red c b a) = T3 n (F red) := by
    rw [show (fun a b c => F red c b a) = (fun a b c => (fun x y z => F red z x y) b a c) from rfl,
      T3_bac n (fun x y z => F red z x y), p4]
  have p0 : T3 n (fun a b c => F red a b c) = T3 n (F red) := rfl
  rw [p0, p1, p2, p3, p4, p5] at h
  omega

/-! ### Mixed angles at a vertex = red degree × blue degree -/

def rdegN (red : Nat → Nat → Bool) (n a : Nat) : Int :=
  sumTo n fun b => if a != b && red a b then 1 else 0

def bdegN (red : Nat → Nat → Bool) (n a : Nat) : Int :=
  sumTo n fun c => if a != c && !red a c then 1 else 0

theorem F_factor (red : Nat → Nat → Bool) (a b c : Nat) :
    F red a b c = (if a != b && red a b then 1 else 0) * (if a != c && !red a c then 1 else 0) := by
  unfold F distinct3
  by_cases hab : a = b
  · subst hab; simp
  by_cases hac : a = c
  · subst hac; simp
  by_cases hbc : b = c
  · subst hbc; cases red a b <;> simp
  have e1 : (a != b) = true := bne_iff_ne.mpr hab
  have e2 : (a != c) = true := bne_iff_ne.mpr hac
  have e3 : (b != c) = true := bne_iff_ne.mpr hbc
  rw [e1, e2, e3]
  cases red a b <;> cases red a c <;> rfl

theorem angles_at (n a : Nat) (red : Nat → Nat → Bool) :
    (sumTo n fun b => sumTo n fun c => F red a b c) = rdegN red n a * bdegN red n a := by
  unfold rdegN bdegN
  simp only [F_factor]
  rw [Int.mul_comm, ← sumTo_smul]
  congr 1; funext b
  rw [Int.mul_comm, ← sumTo_smul]

/-- **Goodman's identity** (ordered form): for every symmetric colouring of K_n,
    #{non-monochromatic ordered triples} = 3 · Σ_a r_a · b_a. -/
theorem goodman (n : Nat) (red : Nat → Nat → Bool) (hs : Symm red) :
    T3 n (M red) = 3 * sumTo n (fun a => rdegN red n a * bdegN red n a) := by
  have h := nonmono_eq_angles n red hs
  have hF : T3 n (F red) = sumTo n (fun a => rdegN red n a * bdegN red n a) := by
    unfold T3; congr 1; funext a; exact angles_at n a red
  rw [hF] at h
  omega

end RamseyCore
