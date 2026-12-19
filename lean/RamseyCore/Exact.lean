/-
  Exact small Ramsey numbers, proved in Lean 4 core:
    R(3,3) = 6, R(3,4) = 9, R(3,5) = 14, R(4,4) = 18.
  Upper bounds: Erdős–Szekeres recursion with the parity step (Recursion.lean, Parity.lean).
  Lower bounds: explicit circulant colourings checked by the kernel (Witnesses.lean).
  The bridge below turns a clique given as a list into an ordered tuple, which is the
  form the Boolean checkers rule out.
-/
import RamseyCore.Parity
import RamseyCore.Witnesses
namespace RamseyCore

/-- sort a list in decreasing order -/
def sortDesc (S : List Nat) : List Nat := S.mergeSort (fun a b => decide (b ≤ a))

theorem sortDesc_perm (S : List Nat) : (sortDesc S).Perm S := List.mergeSort_perm _ _

theorem sortDesc_strict (S : List Nat) (h : S.Nodup) :
    (sortDesc S).Pairwise (fun a b => b < a) := by
  have h1 : (sortDesc S).Pairwise (fun a b => decide (b ≤ a) = true) :=
    List.pairwise_mergeSort (fun a b c h1 h2 => by simp at *; omega) (fun a b => by simp; omega) S
  have h2 : (sortDesc S).Nodup := (sortDesc_perm S).nodup_iff.mpr h
  exact (h1.and h2).imp (fun ⟨p, q⟩ => by simp at p; omega)

/-- a colour class as a 0/1 function: `col red true` = red, `col red false` = blue -/
theorem clique_sorted (red : Nat → Nat → Bool) (S : List Nat) (hS : RedClique red S) :
    RedClique red (sortDesc S) ∧ (sortDesc S).Pairwise (fun a b => b < a) ∧
      (sortDesc S).length = S.length ∧ ∀ x, x ∈ sortDesc S ↔ x ∈ S := by
  have hp := sortDesc_perm S
  refine ⟨⟨hp.nodup_iff.mpr hS.1, fun x hx y hy hxy => hS.2 x (hp.mem_iff.mp hx) y (hp.mem_iff.mp hy) hxy⟩,
    sortDesc_strict S hS.1, hp.length_eq, fun x => hp.mem_iff⟩

theorem blue_as_red (red : Nat → Nat → Bool) (S : List Nat) (hS : BlueClique red S) :
    RedClique (blue red) S :=
  ⟨hS.1, fun x hx y hy hxy => by simp [blue, hS.2 x hx y hy hxy]⟩

theorem no3 (c : Nat → Nat → Bool) (n : Nat) (hc : noClique3 c n) : ¬ HasRed c (List.range n) 3 := by
  rintro ⟨S, hsub, hlen, hcl⟩
  obtain ⟨hR, hP, hL, hM⟩ := clique_sorted c S hcl
  match hT : sortDesc S, hR, hP, hL with
  | [a, b, d], hR, hP, _ =>
    simp [List.pairwise_cons] at hP
    have ha : a < n := List.mem_range.mp (hsub a ((hM a).mp (by rw [hT]; simp)))
    exact hc a ha b hP.1.1 d hP.2 ⟨hR.2 a (by simp) b (by simp) (by omega),
      hR.2 a (by simp) d (by simp) (by omega), hR.2 b (by simp) d (by simp) (by omega)⟩
  | [], _, _, hL | [_], _, _, hL | [_, _], _, _, hL | _ :: _ :: _ :: _ :: _, _, _, hL =>
    simp at hL; omega

theorem no4 (c : Nat → Nat → Bool) (n : Nat) (hc : noClique4 c n) : ¬ HasRed c (List.range n) 4 := by
  rintro ⟨S, hsub, hlen, hcl⟩
  obtain ⟨hR, hP, hL, hM⟩ := clique_sorted c S hcl
  match hT : sortDesc S, hR, hP, hL with
  | [a, b, d, e], hR, hP, _ =>
    simp [List.pairwise_cons] at hP
    have ha : a < n := List.mem_range.mp (hsub a ((hM a).mp (by rw [hT]; simp)))
    exact hc a ha b hP.1.1 d hP.2.1.1 e hP.2.2
      ⟨hR.2 a (by simp) b (by simp) (by omega), hR.2 a (by simp) d (by simp) (by omega),
       hR.2 a (by simp) e (by simp) (by omega), hR.2 b (by simp) d (by simp) (by omega),
       hR.2 b (by simp) e (by simp) (by omega), hR.2 d (by simp) e (by simp) (by omega)⟩
  | [], _, _, hL | [_], _, _, hL | [_, _], _, _, hL | [_, _, _], _, _, hL
  | _ :: _ :: _ :: _ :: _ :: _, _, _, hL => simp at hL; omega

theorem no5 (c : Nat → Nat → Bool) (n : Nat) (hc : noClique5 c n) : ¬ HasRed c (List.range n) 5 := by
  rintro ⟨S, hsub, hlen, hcl⟩
  obtain ⟨hR, hP, hL, hM⟩ := clique_sorted c S hcl
  match hT : sortDesc S, hR, hP, hL with
  | [a, b, d, e, f], hR, hP, _ =>
    simp [List.pairwise_cons] at hP
    have ha : a < n := List.mem_range.mp (hsub a ((hM a).mp (by rw [hT]; simp)))
    exact hc a ha b hP.1.1 d hP.2.1.1 e hP.2.2.1.1 f hP.2.2.2
      ⟨hR.2 a (by simp) b (by simp) (by omega), hR.2 a (by simp) d (by simp) (by omega),
       hR.2 a (by simp) e (by simp) (by omega), hR.2 a (by simp) f (by simp) (by omega),
       hR.2 b (by simp) d (by simp) (by omega), hR.2 b (by simp) e (by simp) (by omega),
       hR.2 b (by simp) f (by simp) (by omega), hR.2 d (by simp) e (by simp) (by omega),
       hR.2 d (by simp) f (by simp) (by omega), hR.2 e (by simp) f (by simp) (by omega)⟩
  | [], _, _, hL | [_], _, _, hL | [_, _], _, _, hL | [_, _, _], _, _, hL | [_, _, _, _], _, _, hL
  | _ :: _ :: _ :: _ :: _ :: _ :: _, _, _, hL => simp at hL; omega

theorem noBlue_of (c : Nat → Nat → Bool) (n k : Nat) (h : ¬ HasRed (blue c) (List.range n) k) :
    ¬ HasBlue c (List.range n) k := fun ⟨S, hs, hl, hc⟩ => h ⟨S, hs, hl, blue_as_red c S hc⟩

theorem circ_symm (n : Nat) (S : List Nat) : Symm (circ n S) := by
  intro i j; simp only [circ]
  by_cases h : i = j
  · subst h; rfl
  · have h' : j ≠ i := fun e => h e.symm
    simp [h, h', Bool.or_comm]

theorem not_ramsey (s t n : Nat) (c : Nat → Nat → Bool) (hs : Symm c)
    (hr : ¬ HasRed c (List.range n) s) (hb : ¬ HasBlue c (List.range n) t) : ¬ Ramsey s t n := by
  intro h
  rcases h c hs (List.range n) List.nodup_range (by simp) with h1 | h1
  · exact hr h1
  · exact hb h1

/-- R(4,4) ≤ 18 = 9 + 9 -/
theorem R44_le_18 : Ramsey 4 4 18 :=
  ramsey_step 3 3 9 9 (by omega) R34_le_9 (ramsey_symm _ _ _ R34_le_9)

theorem R33_eq_6 : Ramsey 3 3 6 ∧ ¬ Ramsey 3 3 5 :=
  ⟨R33_le_6, not_ramsey 3 3 5 c5 (circ_symm _ _) (no3 _ _ R33_gt_5.1)
    (noBlue_of _ _ _ (no3 _ _ R33_gt_5.2))⟩

theorem R34_eq_9 : Ramsey 3 4 9 ∧ ¬ Ramsey 3 4 8 :=
  ⟨R34_le_9, not_ramsey 3 4 8 c8 (circ_symm _ _) (no3 _ _ R34_gt_8.1)
    (noBlue_of _ _ _ (no4 _ _ R34_gt_8.2))⟩

theorem R35_eq_14 : Ramsey 3 5 14 ∧ ¬ Ramsey 3 5 13 :=
  ⟨R35_le_14, not_ramsey 3 5 13 c13 (circ_symm _ _) (no3 _ _ R35_gt_13.1)
    (noBlue_of _ _ _ (no5 _ _ R35_gt_13.2))⟩

theorem R44_eq_18 : Ramsey 4 4 18 ∧ ¬ Ramsey 4 4 17 :=
  ⟨R44_le_18, not_ramsey 4 4 17 p17 (circ_symm _ _) (no4 _ _ R44_gt_17.1)
    (noBlue_of _ _ _ (no4 _ _ R44_gt_17.2))⟩

end RamseyCore
