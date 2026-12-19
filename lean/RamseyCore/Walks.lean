/-
  Walk sequences of a graph satisfy a linear recurrence
  (bridge between graphs and linear recurrence sequences).

  Lean 4 core only: no Mathlib, no native_decide.

  A graph on n vertices is given by a 0/1 adjacency function.
  v k = A^k e is computed by v (k+1) = A (v k).
  General theorem: if the first four vectors satisfy
      v 3 = c2 * v 2 + c1 * v 1 + c0 * v 0,
  then every later vector satisfies the same relation.
  The concrete instance (Paley graph on 17 vertices) checks only
  the starting identity with `decide`; the rest is proved.
-/
namespace RamseyCore

/-- sum of f i for i < n -/
def sumTo : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumTo n f + f n

theorem sumTo_add (n : Nat) (f g : Nat → Int) :
    sumTo n (fun i => f i + g i) = sumTo n f + sumTo n g := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih => simp only [sumTo, ih]; omega

theorem sumTo_smul (n : Nat) (c : Int) (f : Nat → Int) :
    sumTo n (fun i => c * f i) = c * sumTo n f := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih => simp only [sumTo, ih, Int.mul_add]

theorem sumTo_ext (n : Nat) (f g : Nat → Int) (h : ∀ i, i < n → f i = g i) :
    sumTo n f = sumTo n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumTo]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h n (Nat.lt_succ_self n)]

/-- matrix-vector product, vectors are functions Nat → Int on 0..n-1 -/
def mv (n : Nat) (A : Nat → Nat → Int) (x : Nat → Int) : Nat → Int :=
  fun i => sumTo n (fun j => A i j * x j)

/-- linearity of the product for a combination of three vectors -/
theorem mv_comb (n : Nat) (A : Nat → Nat → Int) (x y z : Nat → Int) (a b c : Int) :
    mv n A (fun j => a * x j + b * y j + c * z j)
      = fun i => a * mv n A x i + b * mv n A y i + c * mv n A z i := by
  funext i
  simp only [mv]
  have e : (fun j => A i j * (a * x j + b * y j + c * z j))
      = (fun j => (a * (A i j * x j) + b * (A i j * y j)) + c * (A i j * z j)) := by
    funext j
    simp only [Int.mul_add]
    rw [Int.mul_left_comm (A i j) a, Int.mul_left_comm (A i j) b, Int.mul_left_comm (A i j) c]
  rw [e, sumTo_add, sumTo_add, sumTo_smul, sumTo_smul, sumTo_smul]

/-- the walk sequence v k = A^k x -/
def walk (n : Nat) (A : Nat → Nat → Int) (x : Nat → Int) : Nat → (Nat → Int)
  | 0 => x
  | k + 1 => mv n A (walk n A x k)

/-- General bridge theorem: a recurrence that holds at the start holds forever. -/
theorem walk_recurrence (n : Nat) (A : Nat → Nat → Int) (x : Nat → Int) (c2 c1 c0 : Int)
    (h0 : walk n A x 3 = fun i => c2 * walk n A x 2 i + c1 * walk n A x 1 i + c0 * walk n A x 0 i) :
    ∀ k, walk n A x (k + 3)
      = fun i => c2 * walk n A x (k + 2) i + c1 * walk n A x (k + 1) i + c0 * walk n A x k i := by
  intro k
  induction k with
  | zero => simpa using h0
  | succ k ih =>
    have hl : walk n A x (k + 1 + 3) = mv n A (walk n A x (k + 3)) := rfl
    have hm : mv n A (walk n A x (k + 3))
        = fun i => c2 * walk n A x (k + 1 + 2) i + c1 * walk n A x (k + 1 + 1) i
          + c0 * walk n A x (k + 1) i := by
      have h := congrArg (mv n A) ih
      rw [mv_comb] at h
      exact h
    rw [hl, hm]

/-! ### Instance: Paley graph P17 (the unique R(4,4) critical graph) -/

/-- quadratic residues mod 17 -/
def qr17 (d : Nat) : Bool := [1, 2, 4, 8, 9, 13, 15, 16].contains (d % 17)

def paley17 (i j : Nat) : Int :=
  if i < 17 ∧ j < 17 ∧ i ≠ j ∧ qr17 ((j + 17 - i) % 17) then 1 else 0

/-- start vector: vertex 0 -/
def e0 (i : Nat) : Int := if i = 0 then 1 else 0

/-- minimal polynomial of P17: (x - 8)(x^2 + x - 4) = x^3 - 7x^2 - 12x + 32 -/
theorem paley17_start :
    walk 17 paley17 e0 3
      = fun i => 7 * walk 17 paley17 e0 2 i + 12 * walk 17 paley17 e0 1 i + (-32) * walk 17 paley17 e0 0 i := by
  funext i
  -- outside 0..16 both sides are 0; inside, check by computation
  by_cases hi : i < 17
  · have : ∀ i, i < 17 → walk 17 paley17 e0 3 i
        = 7 * walk 17 paley17 e0 2 i + 12 * walk 17 paley17 e0 1 i + (-32) * walk 17 paley17 e0 0 i := by
      decide
    exact this i hi
  · have h0 : ∀ k, k > 0 → walk 17 paley17 e0 k i = 0 := by
      intro k hk
      cases k with
      | zero => omega
      | succ k =>
        simp only [walk, mv]
        have : (fun j => paley17 i j * walk 17 paley17 e0 k j) = fun _ => 0 := by
          funext j; simp [paley17, hi]
        rw [this]
        clear this
        induction 17 with
        | zero => rfl
        | succ m ih => simp [sumTo, ih]
    rw [h0 3 (by omega), h0 2 (by omega), h0 1 (by omega)]
    simp [walk, e0]
    omega

/-- Number of walks of every length from vertex 0 in P17 satisfies
    w(k+3) = 7 w(k+2) + 12 w(k+1) - 32 w(k), for all k and every end vertex. -/
theorem paley17_walks (k : Nat) (i : Nat) :
    walk 17 paley17 e0 (k + 3) i
      = 7 * walk 17 paley17 e0 (k + 2) i + 12 * walk 17 paley17 e0 (k + 1) i
        + (-32) * walk 17 paley17 e0 k i := by
  have := walk_recurrence 17 paley17 e0 7 12 (-32) paley17_start k
  exact congrFun this i

end RamseyCore
