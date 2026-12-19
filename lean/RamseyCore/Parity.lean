/-
  Parity improvement of the Erdős–Szekeres step (Lean 4 core only):
  if R(s,t+1) ≤ a and R(s+1,t) ≤ b with a, b even, then R(s+1,t+1) ≤ a + b - 1.
  Ingredient: the handshake lemma (sum of red degrees is even), proved by induction.
-/
import RamseyCore.Recursion
namespace RamseyCore

/-- red degree of v inside the list L -/
def rdeg (red : Nat → Nat → Bool) (L : List Nat) (v : Nat) : Nat :=
  (L.filter (fun x => x != v && red v x)).length

/-- sum of red degrees of the vertices of M, degrees taken inside L -/
def sumDeg (red : Nat → Nat → Bool) (L : List Nat) : List Nat → Nat
  | [] => 0
  | v :: M => rdeg red L v + sumDeg red L M

theorem rdeg_cons (red : Nat → Nat → Bool) (w : Nat) (W : List Nat) (v : Nat) :
    rdeg red (w :: W) v = rdeg red W v + (if w != v && red v w then 1 else 0) := by
  unfold rdeg
  by_cases h : (w != v && red v w) = true
  · simp [List.filter_cons, h]
  · simp only [List.filter_cons]; simp at h ⊢
    by_cases hw : w = v
    · subst hw; simp
    · simp [hw] at h ⊢; simp [h]

theorem sumDeg_split (red : Nat → Nat → Bool) (w : Nat) (W M : List Nat) :
    sumDeg red (w :: W) M = sumDeg red W M + (M.filter (fun v => w != v && red v w)).length := by
  induction M with
  | nil => rfl
  | cons v M ih =>
    simp only [sumDeg, ih, rdeg_cons, List.filter_cons]
    by_cases h : (w != v && red v w) = true
    · simp only [h, ite_true, List.length_cons]; omega
    · simp only [h]; simp; omega

theorem count_symm (red : Nat → Nat → Bool) (hs : Symm red) (w : Nat) (W : List Nat) :
    (W.filter (fun v => w != v && red v w)).length = rdeg red W w := by
  unfold rdeg
  congr 1
  apply List.filter_congr
  intro x _
  rw [hs x w]
  by_cases hwx : w = x
  · subst hwx; rfl
  · have hxw : x ≠ w := fun h => hwx h.symm
    have e1 : (w != x) = true := bne_iff_ne.mpr hwx
    have e2 : (x != w) = true := bne_iff_ne.mpr hxw
    rw [e1, e2]

/-- handshake: the sum of red degrees over a list is even -/
theorem handshake (red : Nat → Nat → Bool) (hs : Symm red) (L : List Nat) :
    ∃ e, sumDeg red L L = 2 * e := by
  induction L with
  | nil => exact ⟨0, rfl⟩
  | cons w W ih =>
    obtain ⟨e, he⟩ := ih
    refine ⟨e + rdeg red W w, ?_⟩
    have h1 : sumDeg red (w :: W) (w :: W) = rdeg red (w :: W) w + sumDeg red (w :: W) W := rfl
    rw [h1, sumDeg_split, count_symm red hs, rdeg_cons]
    simp [he]
    omega

/-- the sum of a constant degree -/
theorem sumDeg_const (red : Nat → Nat → Bool) (L M : List Nat) (d : Nat)
    (h : ∀ v ∈ M, rdeg red L v = d) : sumDeg red L M = M.length * d := by
  induction M with
  | nil => simp [sumDeg]
  | cons v M ih =>
    simp only [sumDeg, List.length_cons]
    rw [h v (by simp), ih (fun x hx => h x (by simp [hx]))]
    simp [Nat.succ_mul]; omega

/-- in a duplicate-free list, the other vertices number length - 1 -/
theorem len_others (V : List Nat) (hV : V.Nodup) (v : Nat) (hv : v ∈ V) :
    (V.filter (fun x => x != v)).length + 1 = V.length := by
  induction V with
  | nil => simp at hv
  | cons a W ih =>
    have hW := (List.nodup_cons.mp hV)
    by_cases hav : a = v
    · subst hav
      have : W.filter (fun x => x != a) = W := by
        apply List.filter_eq_self.mpr
        intro x hx; simp; intro hxa; subst hxa; exact hW.1 hx
      simp [List.filter_cons, this]
    · have hvW : v ∈ W := by simp at hv; rcases hv with h | h; exact absurd h.symm hav; exact h
      simp [List.filter_cons, hav, ih hW.2 hvW]

theorem red_blue_split (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) :
    (V.filter (fun x => x != v && red v x)).length + (V.filter (fun x => x != v && !red v x)).length
      = (V.filter (fun x => x != v)).length := by
  induction V with
  | nil => rfl
  | cons a W ih =>
    by_cases h1 : a = v
    · subst h1; simp [List.filter_cons, ih]
    · cases h2 : red v a <;> simp [List.filter_cons, h1, h2, ih] <;> omega

/-- Parity step: a, b even ⇒ R(s+1,t+1) ≤ a + b - 1 -/
theorem ramsey_step_parity (s t a b : Nat) (ha1 : 1 ≤ a) (hb1 : 1 ≤ b)
    (hae : a % 2 = 0) (hbe : b % 2 = 0)
    (ha : Ramsey s (t + 1) a) (hb : Ramsey (s + 1) t b) :
    Ramsey (s + 1) (t + 1) (a + b - 1) := by
  intro red hs V hV hl
  by_cases hbig : a + b ≤ V.length
  · exact ramsey_step s t a b ha1 ha hb red hs V hV hbig
  · have hn : V.length = a + b - 1 := by omega
    by_cases hr : HasRed red V (s + 1)
    · exact Or.inl hr
    by_cases hbl : HasBlue red V (t + 1)
    · exact Or.inr hbl
    exfalso
    -- every vertex has red degree exactly a - 1
    have hdeg : ∀ v ∈ V, rdeg red V v = a - 1 := by
      intro v hv
      have h1 := red_degree_window s t a ha red hs V hV hr hbl v hv
      have h2 := blue_degree_window s t b hb red hs V hV hr hbl v hv
      have h3 := red_blue_split red V v
      have h4 := len_others V hV v hv
      unfold rdeg; omega
    obtain ⟨e, he⟩ := handshake red hs V
    rw [sumDeg_const red V V (a - 1) hdeg, hn] at he
    -- (a+b-1)(a-1) is odd when a, b are even
    have hodd : ((a + b - 1) * (a - 1)) % 2 = 1 := by
      obtain ⟨k, rfl⟩ : ∃ k, a = 2 * k + 2 := ⟨a / 2 - 1, by omega⟩
      obtain ⟨m, rfl⟩ : ∃ m, b = 2 * m + 2 := ⟨b / 2 - 1, by omega⟩
      have : (2 * k + 2 + (2 * m + 2) - 1) * (2 * k + 2 - 1) = (2 * (k + m + 1) + 1) * (2 * k + 1) := by
        congr 1 <;> omega
      rw [this]; simp [Nat.mul_mod, Nat.add_mod, Nat.mul_mod_right]
    omega

/-- R(3,4) ≤ 9 (exact: the circulant C8(1,4) shows R(3,4) > 8) -/
theorem R34_le_9 : Ramsey 3 4 9 :=
  ramsey_step_parity 2 3 4 6 (by omega) (by omega) (by decide) (by decide) (ramsey_two 3) R33_le_6

/-- R(3,5) ≤ 14 (exact: C13(1,5) shows R(3,5) > 13) -/
theorem R35_le_14 : Ramsey 3 5 14 :=
  ramsey_step 2 4 5 9 (by omega) (ramsey_two 4) R34_le_9

/-- In any colouring with no red K5 and no blue K5, every red edge has at most 13
    common red neighbours — exactly the value reached by all known R(5,5) graphs. -/
theorem R55_red_edge_window_13 (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5)
    (u v : Nat) (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v) (hred : red u v = true) :
    (V.filter (fun x => x != u && x != v && red u x && red v x)).length < 14 :=
  red_edge_window 3 4 14 R35_le_14 red hs V hV hr hb u v hu hv huv hred

end RamseyCore
