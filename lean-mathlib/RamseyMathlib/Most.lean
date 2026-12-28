import RamseyMathlib.Basic
import RamseyCore.ZeroLadunek

/-!
  Most między czystym RamseyCore (listy, `Nat → Nat → Bool`) a Mathlib (`Sym2 (Fin n) → Bool`, `SimpleGraph`,
  `ValuedCSP`). Claude, 28.12.2026.

  * `good_iff_core`: dobre kolorowanie w Mathlib ⇔ brak klik w sensie RamseyCore;
  * `toFun_update`: zmiana koloru jednej krawędzi w Mathlib to `flip` w RamseyCore;
  * `zero_charge_isolated`: twierdzenie „ładunek zero ⇒ pełne zamrożenie” (RamseyCore.zero_charge_frozen)
    przeniesione do języka Mathlib: każde dobre kolorowanie brzegowe jest rozwiązaniem izolowanym
    instancji `ValuedCSP`. Wnioski dla (3,3) na 5, (3,5) na 13, (4,4) na 17 wierzchołkach.
-/

open Finset

namespace RamseyMathlib

variable {n : ℕ}

/-- kolorowanie Mathlib jako funkcja RamseyCore (poza wierzchołkami 0..n-1: niebieskie) -/
def toFun (x : Colouring n) : Nat → Nat → Bool :=
  fun i j => if h : i < n ∧ j < n then x s(⟨i, h.1⟩, ⟨j, h.2⟩) else false

theorem toFun_symm (x : Colouring n) : RamseyCore.Symm (toFun x) := by
  intro i j
  unfold toFun
  by_cases h : i < n ∧ j < n
  · rw [dif_pos h, dif_pos ⟨h.2, h.1⟩, Sym2.eq_swap]
  · rw [dif_neg h, dif_neg (fun h' => h ⟨h'.2, h'.1⟩)]

theorem toFun_fin (x : Colouring n) (a b : Fin n) : toFun x a.val b.val = x s(a, b) := by
  unfold toFun; rw [dif_pos ⟨a.isLt, b.isLt⟩]

/-- lista RamseyCore z kliką koloru c ⇔ zanurzenie Fin k ↪ Fin n z jednokolorową kopią K_k -/
theorem list_clique_iff (x : Colouring n) (c : Bool) (k : ℕ) :
    (∃ S : List Nat, (∀ y ∈ S, y ∈ List.range n) ∧ S.length = k ∧ S.Nodup ∧
        ∀ y ∈ S, ∀ z ∈ S, y ≠ z → toFun x y z = c) ↔
      ∃ S : Fin k ↪ Fin n, MonoAt x c S := by
  constructor
  · rintro ⟨S, hsub, hlen, hnd, hcl⟩
    have hk : ∀ i : Fin k, i.val < S.length := fun i => by rw [hlen]; exact i.isLt
    have hlt : ∀ i : Fin k, S[i.val]'(hk i) < n := fun i =>
      List.mem_range.mp (hsub _ (List.getElem_mem _))
    refine ⟨⟨fun i => ⟨S[i.val]'(hk i), hlt i⟩, ?_⟩, ?_⟩
    · intro i j hij
      have h2 := congrArg Fin.val hij
      simp only at h2
      exact Fin.ext ((List.Nodup.getElem_inj_iff hnd).mp h2)
    · intro i j hij
      have hne : S[i.val]'(hk i) ≠ S[j.val]'(hk j) := by
        intro h
        exact hij (Fin.ext ((List.Nodup.getElem_inj_iff hnd).mp h))
      have := hcl _ (List.getElem_mem _) _ (List.getElem_mem _) hne
      show x s(⟨S[i.val]'(hk i), hlt i⟩, ⟨S[j.val]'(hk j), hlt j⟩) = c
      rw [← toFun_fin x]
      exact this
  · rintro ⟨S, hS⟩
    refine ⟨List.ofFn (fun i => (S i).val), ?_, by simp, ?_, ?_⟩
    · intro y hy
      rw [List.mem_ofFn] at hy
      obtain ⟨i, rfl⟩ := hy
      exact List.mem_range.mpr (S i).isLt
    · rw [List.nodup_ofFn]
      intro i j h
      exact S.injective (Fin.ext h)
    · intro y hy z hz hyz
      rw [List.mem_ofFn] at hy hz
      obtain ⟨i, rfl⟩ := hy
      obtain ⟨j, rfl⟩ := hz
      rw [toFun_fin]
      exact hS i j (fun h => hyz (by rw [h]))

theorem hasRed_iff (x : Colouring n) (k : ℕ) :
    RamseyCore.HasRed (toFun x) (List.range n) k ↔ ∃ S : Fin k ↪ Fin n, MonoAt x true S := by
  rw [← list_clique_iff]
  simp only [RamseyCore.HasRed, RamseyCore.RedClique]

theorem hasBlue_iff (x : Colouring n) (k : ℕ) :
    RamseyCore.HasBlue (toFun x) (List.range n) k ↔ ∃ S : Fin k ↪ Fin n, MonoAt x false S := by
  rw [← list_clique_iff]
  simp only [RamseyCore.HasBlue, RamseyCore.BlueClique]

/-- dobre kolorowanie w Mathlib ⇔ brak klik w RamseyCore -/
theorem good_iff_core (s t : ℕ) (x : Colouring n) :
    Good s t x ↔ ¬ RamseyCore.HasRed (toFun x) (List.range n) s ∧
      ¬ RamseyCore.HasBlue (toFun x) (List.range n) t := by
  rw [good_iff, hasRed_iff, hasBlue_iff]
  simp only [not_exists]

/-- zmiana koloru jednej krawędzi w Mathlib to `flip` w RamseyCore -/
theorem toFun_update (x : Colouring n) (a b : Fin n) :
    toFun (Function.update x s(a, b) (!x s(a, b))) = RamseyCore.flip (toFun x) a.val b.val := by
  funext i j
  unfold RamseyCore.flip
  by_cases h : i < n ∧ j < n
  · have e1 : toFun (Function.update x s(a, b) (!x s(a, b))) i j =
        Function.update x s(a, b) (!x s(a, b)) s(⟨i, h.1⟩, ⟨j, h.2⟩) := by
      unfold toFun; rw [dif_pos h]
    have e2 : toFun x i j = x s(⟨i, h.1⟩, ⟨j, h.2⟩) := by unfold toFun; rw [dif_pos h]
    rw [e1, e2]
    by_cases hc : (i = a.val ∧ j = b.val) ∨ (i = b.val ∧ j = a.val)
    · rw [if_pos hc]
      have hs : s((⟨i, h.1⟩ : Fin n), ⟨j, h.2⟩) = s(a, b) := by
        rcases hc with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
        · rfl
        · exact Sym2.eq_swap
      rw [hs, Function.update_self]
    · rw [if_neg hc, Function.update_of_ne]
      intro hs
      apply hc
      rcases Sym2.eq_iff.mp hs with ⟨h1, h2⟩ | ⟨h1, h2⟩
      · exact Or.inl ⟨congrArg Fin.val h1, congrArg Fin.val h2⟩
      · exact Or.inr ⟨congrArg Fin.val h1, congrArg Fin.val h2⟩
  · have e1 : toFun (Function.update x s(a, b) (!x s(a, b))) i j = false := by
      unfold toFun; rw [dif_neg h]
    have e2 : toFun x i j = false := by unfold toFun; rw [dif_neg h]
    have hc : ¬ ((i = a.val ∧ j = b.val) ∨ (i = b.val ∧ j = a.val)) := by
      rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
      · exact h ⟨a.isLt, b.isLt⟩
      · exact h ⟨b.isLt, a.isLt⟩
    rw [e1, if_neg hc, e2]

/-- **ładunek zero ⇒ pełne zamrożenie**, w języku Mathlib: jeśli R(s,t+1) ≤ a, R(s+1,t) ≤ b i n = a + b − 1,
    to każde dobre (s+1,t+1)-kolorowanie K_n jest rozwiązaniem izolowanym instancji ValuedCSP -/
theorem zero_charge_isolated (s t a b : ℕ) (ha1 : 1 ≤ a) (hb1 : 1 ≤ b)
    (ha : RamseyCore.Ramsey s (t + 1) a) (hb : RamseyCore.Ramsey (s + 1) t b)
    (hn : n = a + b - 1) (x : Colouring n) (h : Good (s + 1) (t + 1) x) :
    Isolated (s + 1) (t + 1) x := by
  have hc := (good_iff_core _ _ x).1 h
  refine ⟨h, fun e => ?_⟩
  refine Sym2.ind (f := fun e => ¬ e.IsDiag → FrozenVar (inst n (s + 1) (t + 1)) x e) (fun p q => ?_) e
  · intro he
    have hpq : p ≠ q := fun h' => he (Sym2.mk_isDiag_iff.mpr h')
    apply (frozen_iff h _).2
    rw [good_iff_core, toFun_update]
    intro ⟨hr, hbl⟩
    have := RamseyCore.zero_charge_frozen s t a b ha1 hb1 ha hb (toFun x) (toFun_symm x)
      (List.range n) List.nodup_range (by simp [hn]) hc.1 hc.2 p.val q.val
      (List.mem_range.mpr p.isLt) (List.mem_range.mpr q.isLt) (fun h' => hpq (Fin.ext h'))
    rcases this with h1 | h1
    · exact hr h1
    · exact hbl h1

/-- (3,5) na 13 wierzchołkach: każde dobre kolorowanie jest izolowane -/
theorem R35_isolated (x : Colouring 13) (h : Good 3 5 x) : Isolated 3 5 x :=
  zero_charge_isolated 2 4 5 9 (by omega) (by omega) (RamseyCore.ramsey_two 4) RamseyCore.R34_le_9
    (by omega) x h

/-- (4,4) na 17 wierzchołkach: każde dobre kolorowanie jest izolowane -/
theorem R44_isolated (x : Colouring 17) (h : Good 4 4 x) : Isolated 4 4 x :=
  zero_charge_isolated 3 3 9 9 (by omega) (by omega) RamseyCore.R34_le_9
    (RamseyCore.ramsey_symm _ _ _ RamseyCore.R34_le_9) (by omega) x h

end RamseyMathlib
