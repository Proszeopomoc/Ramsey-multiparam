import RamseyCore.CoreCover43

namespace RamseyCore.CoreCover43

/-- A red clique in one part and a red clique among its common neighbours
    form one red clique. The parts may use arbitrary vertex labels. -/
theorem joinRed (c : Colour) (hc : Symm c) (Q S : List Nat)
    (hq : RedClique c Q) (hs : RedClique c S)
    (disj : ∀ x ∈ Q, ∀ y ∈ S, x ≠ y)
    (cross : ∀ x ∈ Q, ∀ y ∈ S, c x y = true) : RedClique c (Q ++ S) := by
  induction Q with
  | nil => exact hs
  | cons a Q ih =>
    have tail : RedClique c Q := ⟨(List.nodup_cons.mp hq.1).2,
      fun x hx y hy => hq.2 x (by simp [hx]) y (by simp [hy])⟩
    have H := ih tail (fun x hx => disj x (by simp [hx]))
      (fun x hx => cross x (by simp [hx]))
    apply extend_red c hc a (Q ++ S) H
    · intro ha
      rcases List.mem_append.mp ha with h | h
      · exact (List.nodup_cons.mp hq.1).1 h
      · exact disj a (by simp) a h rfl
    · intro x hx
      rcases List.mem_append.mp hx with h | h
      · exact hq.2 a (by simp) x (by simp [h]) (fun e => (List.nodup_cons.mp hq.1).1 (e ▸ h))
      · exact cross a (by simp) x h

/-- C lies on the blue side of v. All its vertices see Q in red.
    Either outcome of the smaller Ramsey theorem would create a monochromatic five. -/
theorem cross_bound (c : Colour) (hc : Symm c) (V : List Nat) (hn : ¬ Mono5 c V)
    (v : Nat) (hv : v ∈ V) (Q C : List Nat) (hq : RedClique c Q) (hC : C.Nodup)
    (qsub : ∀ x ∈ Q, x ∈ V) (csub : ∀ x ∈ C, x ∈ V)
    (disj : ∀ x ∈ Q, ∀ y ∈ C, x ≠ y)
    (cross : ∀ x ∈ Q, ∀ y ∈ C, c x y = true)
    (side : ∀ y ∈ C, y ≠ v ∧ c v y = false)
    (t m : Nat) (size : Q.length + t = 5) (small : Ramsey t 4 m) :
    C.length < m := by
  apply Nat.lt_of_not_le
  intro h
  rcases small c hc C hC h with ⟨S, sub, len, red⟩ | ⟨S, sub, len, blue⟩
  · apply hn
    left
    refine ⟨Q ++ S, ?_, by simpa [len] using size, joinRed c hc Q S hq red
      (fun x hx y hy => disj x hx y (sub y hy))
      (fun x hx y hy => cross x hx y (sub y hy))⟩
    intro x hx
    rcases List.mem_append.mp hx with hq' | hs'
    · exact qsub x hq'
    · exact csub x (sub x hs')
  · apply hn
    right
    refine ⟨v :: S, ?_, by simp [len], extend_blue c hc v S blue ?_ ?_⟩
    · intro x hx
      rcases List.mem_cons.mp hx with rfl | hs'
      · exact hv
      · exact csub x (sub x hs')
    · intro hvs
      exact (side v (sub v hvs)).1 rfl
    · intro y hy
      exact (side y (sub y hy)).2

def crossLimit (q : Nat) := if q = 1 then 18 else if q = 2 then 9 else 4

theorem small_bounds (q : Nat) (h : q = 1 ∨ q = 2 ∨ q = 3) :
    Ramsey (5-q) 4 (crossLimit q) := by
  rcases h with rfl | rfl | rfl
  · exact ramsey_step 3 3 9 9 (by decide) R34_le_9 (ramsey_symm 3 4 9 R34_le_9)
  · exact R34_le_9
  · exact ramsey_two 3

/-- Doubled coordinates avoid rationals. A mixed five has i*(5-i)
    undecided cross edges. The all-half point satisfies either colour cut
    with slack, for every split and every admissible fixed pair of interiors. -/
theorem half_survives_mixed_five (i : Nat) (lo : 1 ≤ i) (hi : i ≤ 4) :
    let k := i * (5-i)
    (k = 4 ∨ k = 6) ∧ 2 < k ∧ k < 2*(k-1) := by
  have cases' : i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 := by omega
  rcases cases' with rfl | rfl | rfl | rfl <;> decide

end RamseyCore.CoreCover43
