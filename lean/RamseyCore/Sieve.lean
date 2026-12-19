/-
  First inequality sieve, fully kernel-checked from scratch:  R(5,5) ≤ 58.

  For a 2-colouring of K_n (vertices 0..n-1) with no red K5 and no blue K5:
   * every red edge lies in at most 13 red triangles, every blue edge in at most
     13 blue triangles (edge window, from R(3,5) = 14 proved in Parity.lean);
   * Goodman: #non-monochromatic ordered triples = 3 Σ r_a b_a, and r_a + b_a = n - 1.
  Counting ordered triples:
     n(n-1)(n-2) = nonmono + red + blue ≤ 3 Σ r_a b_a + 13 Σ r_a + 13 Σ b_a,
  and 4 r_a b_a ≤ (n-1)^2. For n = 58 these are incompatible.
-/
import RamseyCore.Goodman
import RamseyCore.Parity
import RamseyCore.Exact
namespace RamseyCore

/-! ### Elementary facts about sumTo -/

theorem sumTo_mono (n : Nat) (f g : Nat → Int) (h : ∀ i, i < n → f i ≤ g i) :
    sumTo n f ≤ sumTo n g := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih =>
    simp only [sumTo]
    have := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have := h n (Nat.lt_succ_self n)
    omega

theorem sumTo_const (n : Nat) (k : Int) : sumTo n (fun _ => k) = n * k := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih => simp only [sumTo, ih]; simp [Int.add_mul]

theorem count_eq_filter (n : Nat) (p : Nat → Bool) :
    sumTo n (fun c => if p c then 1 else 0) = (((List.range n).filter p).length : Int) := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih =>
    simp only [sumTo, ih, List.range_succ, List.filter_append, List.length_append]
    cases h : p n <;> simp [h]

theorem count_ne (n a : Nat) (ha : a < n) : sumTo n (fun b => if a != b then 1 else 0) = n - 1 := by
  induction n with
  | zero => omega
  | succ n ih =>
    simp only [sumTo]
    by_cases han : a = n
    · subst han
      have : sumTo a (fun b => if a != b then (1:Int) else 0) = a := by
        rw [sumTo_ext a _ (fun _ => 1) (fun i hi => by
          have : (a != i) = true := bne_iff_ne.mpr (by omega)
          simp [this])]
        simp [sumTo_const]
      rw [this]; simp
    · have : (a != n) = true := bne_iff_ne.mpr han
      rw [ih (by omega), this]
      simp only [ite_true]
      omega

/-! ### Degrees -/

theorem rdeg_add_bdeg (red : Nat → Nat → Bool) (n a : Nat) (ha : a < n) :
    rdegN red n a + bdegN red n a = n - 1 := by
  unfold rdegN bdegN
  rw [← sumTo_add, ← count_ne n a ha]
  congr 1; funext b
  cases h1 : (a != b) <;> cases h2 : red a b <;> simp

theorem four_mul_le (r b : Int) : 4 * (r * b) ≤ (r + b) * (r + b) := by
  have h : 0 ≤ (r - b) * (r - b) := by
    by_cases hx : 0 ≤ r - b
    · exact Int.mul_nonneg hx hx
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have e : (r - b) * (r - b) = (r + b) * (r + b) - 4 * (r * b) := by
    simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_comm b r]
    omega
  omega

/-! ### Triangles through an edge -/

def R3 (red : Nat → Nat → Bool) (a b c : Nat) : Int :=
  if distinct3 a b c && red a b && red a c && red b c then 1 else 0

def B3 (red : Nat → Nat → Bool) (a b c : Nat) : Int :=
  if distinct3 a b c && !red a b && !red a c && !red b c then 1 else 0

def D3 (a b c : Nat) : Int := if distinct3 a b c then 1 else 0

theorem split3 (red : Nat → Nat → Bool) (a b c : Nat) :
    D3 a b c = M red a b c + R3 red a b c + B3 red a b c := by
  unfold D3 M R3 B3
  cases distinct3 a b c <;> cases red a b <;> cases red a c <;> cases red b c <;> rfl

theorem R3_factor (red : Nat → Nat → Bool) (a b c : Nat) :
    R3 red a b c = (if a != b && red a b then 1 else 0) *
      (if c != a && c != b && red a c && red b c then 1 else 0) := by
  unfold R3 distinct3
  have s1 : (a != c) = (c != a) := by
    by_cases h : a = c
    · subst h; rfl
    · rw [bne_iff_ne.mpr h, bne_iff_ne.mpr (fun e => h e.symm)]
  have s2 : (b != c) = (c != b) := by
    by_cases h : b = c
    · subst h; rfl
    · rw [bne_iff_ne.mpr h, bne_iff_ne.mpr (fun e => h e.symm)]
  rw [s1, s2]
  cases (a != b) <;> cases red a b <;> cases (c != a) <;> cases (c != b) <;>
    cases red a c <;> cases red b c <;> rfl

/-- a red edge is in at most 13 red triangles (as an ordered count over c) -/
theorem red_edge_tri (red : Nat → Nat → Bool) (hs : Symm red) (n : Nat)
    (hr : ¬ HasRed red (List.range n) 5) (hb : ¬ HasBlue red (List.range n) 5) (a b : Nat)
    (ha : a < n) (hbn : b < n) :
    (sumTo n fun c => R3 red a b c) ≤ 13 * (if a != b && red a b then 1 else 0) := by
  simp only [R3_factor]
  cases h : (a != b && red a b)
  · simp [sumTo_const]
  · simp only [ite_true, Int.one_mul, Int.mul_one]
    simp at h
    rw [count_eq_filter]
    have hw := R55_red_edge_window_13 red hs (List.range n) List.nodup_range hr hb a b
      (List.mem_range.mpr ha) (List.mem_range.mpr hbn) h.1 h.2
    have : (List.filter (fun c => c != a && c != b && red a c && red b c) (List.range n))
        = (List.filter (fun x => x != a && x != b && red a x && red b x) (List.range n)) := rfl
    omega

theorem blue_symm (red : Nat → Nat → Bool) (hs : Symm red) : Symm (blue red) := by
  intro x y; simp [blue, hs x y]

theorem noRed_blue (red : Nat → Nat → Bool) (V : List Nat) (k : Nat) (h : ¬ HasBlue red V k) :
    ¬ HasRed (blue red) V k := by
  rintro ⟨S, hs, hl, hc⟩
  exact h ⟨S, hs, hl, hc.1, fun x hx y hy hxy => by simpa [blue] using hc.2 x hx y hy hxy⟩

theorem noBlue_blue (red : Nat → Nat → Bool) (V : List Nat) (k : Nat) (h : ¬ HasRed red V k) :
    ¬ HasBlue (blue red) V k := by
  rintro ⟨S, hs, hl, hc⟩
  exact h ⟨S, hs, hl, hc.1, fun x hx y hy hxy => by simpa [blue] using hc.2 x hx y hy hxy⟩

theorem B3_eq (red : Nat → Nat → Bool) (a b c : Nat) : B3 red a b c = R3 (blue red) a b c := by
  unfold B3 R3 blue; rfl

/-! ### The sieve -/

theorem T3_mono (n : Nat) (f g : Nat → Nat → Nat → Int) (h : ∀ a b c, f a b c ≤ g a b c) :
    T3 n f ≤ T3 n g := by
  unfold T3
  apply sumTo_mono; intro a _; apply sumTo_mono; intro b _; apply sumTo_mono; intro c _; exact h a b c

theorem tri_bound (red : Nat → Nat → Bool) (hs : Symm red) (n : Nat)
    (hr : ¬ HasRed red (List.range n) 5) (hb : ¬ HasBlue red (List.range n) 5) :
    T3 n (R3 red) ≤ 13 * sumTo n (fun a => rdegN red n a) := by
  unfold T3 rdegN
  rw [← sumTo_smul]
  apply sumTo_mono; intro a ha
  rw [← sumTo_smul]
  apply sumTo_mono; intro b hbn
  exact red_edge_tri red hs n hr hb a b ha hbn

/-- the counting inequality behind the sieve, for every n -/
theorem sieve_ineq (red : Nat → Nat → Bool) (hs : Symm red) (n : Nat)
    (hr : ¬ HasRed red (List.range n) 5) (hb : ¬ HasBlue red (List.range n) 5) :
    T3 n D3 ≤ 3 * sumTo n (fun a => rdegN red n a * bdegN red n a)
      + 13 * sumTo n (fun a => rdegN red n a) + 13 * sumTo n (fun a => bdegN red n a) := by
  have hsplit : T3 n D3 = T3 n (M red) + T3 n (R3 red) + T3 n (B3 red) := by
    rw [← T3_add, ← T3_add]; congr 1; funext a b c; exact split3 red a b c
  have hG := goodman n red hs
  have hR := tri_bound red hs n hr hb
  have hB : T3 n (B3 red) ≤ 13 * sumTo n (fun a => bdegN red n a) := by
    have e : B3 red = R3 (blue red) := funext fun a => funext fun b => funext fun c => B3_eq red a b c
    rw [e]
    have := tri_bound (blue red) (blue_symm red hs) n (noRed_blue red _ 5 hb) (noBlue_blue red _ 5 hr)
    have e2 : (fun a => rdegN (blue red) n a) = (fun a => bdegN red n a) := by
      funext a; unfold rdegN bdegN blue; rfl
    rw [e2] at this; exact this
  omega

/-- number of ordered triples of distinct vertices among 58 -/
theorem T3_D3_58 : T3 58 D3 = 58 * 57 * 56 := by decide +kernel

/-- **R(5,5) ≤ 58**, from scratch: every 2-colouring of K58 has a monochromatic K5. -/
theorem R55_le_58 (red : Nat → Nat → Bool) (hs : Symm red) :
    HasRed red (List.range 58) 5 ∨ HasBlue red (List.range 58) 5 := by
  by_cases hr : HasRed red (List.range 58) 5
  · exact Or.inl hr
  by_cases hb : HasBlue red (List.range 58) 5
  · exact Or.inr hb
  exfalso
  have h := sieve_ineq red hs 58 hr hb
  rw [T3_D3_58] at h
  -- r_a + b_a = 57 and 4 r_a b_a ≤ 57^2
  have hsum : sumTo 58 (fun a => rdegN red 58 a) + sumTo 58 (fun a => bdegN red 58 a) = 58 * 57 := by
    rw [← sumTo_add]
    rw [sumTo_ext 58 _ (fun _ => 57) (fun a ha => by have := rdeg_add_bdeg red 58 a ha; simpa using this)]
    simp [sumTo_const]
  have hprod : 4 * sumTo 58 (fun a => rdegN red 58 a * bdegN red 58 a) ≤ 58 * (57 * 57) := by
    rw [← sumTo_smul]
    have : sumTo 58 (fun a => 4 * (rdegN red 58 a * bdegN red 58 a)) ≤ sumTo 58 (fun _ => 57 * 57) := by
      apply sumTo_mono; intro a ha
      have e := rdeg_add_bdeg red 58 a ha
      have f := four_mul_le (rdegN red 58 a) (bdegN red 58 a)
      rw [e] at f; simpa using f
    rw [sumTo_const] at this; simpa using this
  omega

end RamseyCore
