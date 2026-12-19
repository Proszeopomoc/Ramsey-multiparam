/-
  Kernel-checked lower-bound witnesses for small Ramsey numbers,
  and Goodman's triangle identity checked on the same graphs.

  Lean 4 core only: no Mathlib, no native_decide.

  A 2-colouring of K_n is a symmetric Bool function `red i j`.
  `noRedClique red n k`: no k vertices pairwise red.
  `noBlueClique red n k`: no k vertices pairwise blue (non-red).
  Quantifiers run over strictly decreasing indices a > b > c ...,
  so the kernel enumerates each k-subset once.
-/
namespace RamseyCore

def blue (red : Nat → Nat → Bool) (i j : Nat) : Bool := !red i j

def noClique3 (c : Nat → Nat → Bool) (n : Nat) : Prop :=
  ∀ a, a < n → ∀ b, b < a → ∀ d, d < b → ¬ (c a b = true ∧ c a d = true ∧ c b d = true)

def noClique4 (c : Nat → Nat → Bool) (n : Nat) : Prop :=
  ∀ a, a < n → ∀ b, b < a → ∀ d, d < b → ∀ e, e < d →
    ¬ (c a b = true ∧ c a d = true ∧ c a e = true ∧ c b d = true ∧ c b e = true ∧ c d e = true)

def noClique5 (c : Nat → Nat → Bool) (n : Nat) : Prop :=
  ∀ a, a < n → ∀ b, b < a → ∀ d, d < b → ∀ e, e < d → ∀ f, f < e →
    ¬ (c a b = true ∧ c a d = true ∧ c a e = true ∧ c a f = true ∧
       c b d = true ∧ c b e = true ∧ c b f = true ∧
       c d e = true ∧ c d f = true ∧ c e f = true)



/-! Boolean checkers and their soundness (proved once, for every graph). -/
def chk3 (c : Nat → Nat → Bool) (n : Nat) : Bool :=
  (List.range n).all fun a => (List.range a).all fun b => (List.range b).all fun d =>
    !(c a b && c a d && c b d)
def chk4 (c : Nat → Nat → Bool) (n : Nat) : Bool :=
  (List.range n).all fun a => (List.range a).all fun b => (List.range b).all fun d =>
    (List.range d).all fun e => !(c a b && c a d && c a e && c b d && c b e && c d e)
def chk5 (c : Nat → Nat → Bool) (n : Nat) : Bool :=
  (List.range n).all fun a => (List.range a).all fun b => (List.range b).all fun d =>
    (List.range d).all fun e => (List.range e).all fun f =>
      !(c a b && c a d && c a e && c a f && c b d && c b e && c b f && c d e && c d f && c e f)

theorem chk3_sound (c : Nat → Nat → Bool) (n : Nat) (h : chk3 c n = true) : noClique3 c n := by
  intro a ha b hb d hd hc
  simp only [chk3, List.all_eq_true, List.mem_range] at h
  have := h a ha b hb d hd
  simp [hc.1, hc.2.1, hc.2.2] at this
theorem chk4_sound (c : Nat → Nat → Bool) (n : Nat) (h : chk4 c n = true) : noClique4 c n := by
  intro a ha b hb d hd e he hc
  simp only [chk4, List.all_eq_true, List.mem_range] at h
  have := h a ha b hb d hd e he
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := hc
  simp [h1, h2, h3, h4, h5, h6] at this
theorem chk5_sound (c : Nat → Nat → Bool) (n : Nat) (h : chk5 c n = true) : noClique5 c n := by
  intro a ha b hb d hd e he f hf hc
  simp only [chk5, List.all_eq_true, List.mem_range] at h
  have := h a ha b hb d hd e he f hf
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := hc
  simp [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10] at this

/-! Pruned checker: descends only into vertices adjacent (in colour c) to all chosen ones.
    Same soundness guarantee, far less work for large graphs. -/
def chk5p (c : Nat → Nat → Bool) (n : Nat) : Bool :=
  (List.range n).all fun a => (List.range a).all fun b => !c a b ||
    (List.range b).all fun d => !(c a d && c b d) ||
      (List.range d).all fun e => !(c a e && c b e && c d e) ||
        (List.range e).all fun f => !(c a f && c b f && c d f && c e f)

theorem chk5p_sound (c : Nat → Nat → Bool) (n : Nat) (h : chk5p c n = true) : noClique5 c n := by
  intro a ha b hb d hd e he f hf hc
  simp only [chk5p, List.all_eq_true, List.mem_range] at h
  have := h a ha b hb
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := hc
  simp [h1] at this
  have := this d hd
  simp [h2, h5] at this
  have := this e he
  simp [h3, h6, h8] at this
  have := this f hf
  simp [h4, h7, h9, h10] at this

/-- circulant graph on n vertices with connection set S (distances) -/
def circ (n : Nat) (S : List Nat) (i j : Nat) : Bool :=
  i ≠ j && (S.contains ((j + n - i) % n) || S.contains ((i + n - j) % n))

/-- R(3,3) > 5: the pentagon -/
def c5 := circ 5 [1]
theorem R33_gt_5 : noClique3 c5 5 ∧ noClique3 (blue c5) 5 :=
  ⟨chk3_sound _ _ (by decide +kernel), chk3_sound _ _ (by decide +kernel)⟩

/-- R(3,4) > 8: circulant C8(1,4) -/
def c8 := circ 8 [1, 4]
theorem R34_gt_8 : noClique3 c8 8 ∧ noClique4 (blue c8) 8 :=
  ⟨chk3_sound _ _ (by decide +kernel), chk4_sound _ _ (by decide +kernel)⟩

/-- R(3,5) > 13: cubic residues mod 13, distances {1,5} (i.e. ±1, ±5) -/
def c13 := circ 13 [1, 5]
theorem R35_gt_13 : noClique3 c13 13 ∧ noClique5 (blue c13) 13 :=
  ⟨chk3_sound _ _ (by decide +kernel), chk5_sound _ _ (by decide +kernel)⟩

/-- R(4,4) > 17: Paley graph, quadratic residues mod 17 -/
def p17 := circ 17 [1, 2, 4, 8]
theorem R44_gt_17 : noClique4 p17 17 ∧ noClique4 (blue p17) 17 :=
  ⟨chk4_sound _ _ (by decide +kernel), chk4_sound _ _ (by decide +kernel)⟩

/-! ### Goodman's identity, checked on these graphs
  monochromatic triangles = C(n,3) - (1/2) * sum_i d_i (n-1-d_i)
  written without division: 2 * mono = 2*C(n,3) - sum_i d_i (n-1-d_i) -/

def cnt (n : Nat) (p : Nat → Bool) : Nat := ((List.range n).filter p).length

def deg (red : Nat → Nat → Bool) (n i : Nat) : Nat := cnt n (fun j => red i j)

def mono (red : Nat → Nat → Bool) (n : Nat) : Nat :=
  ((List.range n).flatMap fun a => (List.range a).flatMap fun b => (List.range b).map fun d => (a, b, d)).countP
    fun (a, b, d) => (red a b == red a d) && (red a b == red b d)

def goodmanRHS (red : Nat → Nat → Bool) (n : Nat) : Nat :=
  n * (n - 1) * (n - 2) / 3 - (List.range n).foldl (fun s i => s + deg red n i * (n - 1 - deg red n i)) 0

theorem goodman_c5  : 2 * mono c5 5 = goodmanRHS c5 5 := by decide +kernel
theorem goodman_c8  : 2 * mono c8 8 = goodmanRHS c8 8 := by decide +kernel
theorem goodman_c13 : 2 * mono c13 13 = goodmanRHS c13 13 := by decide +kernel
theorem goodman_p17 : 2 * mono p17 17 = goodmanRHS p17 17 := by decide +kernel

end RamseyCore
