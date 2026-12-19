/-
  R(5,5) > 42 in the same form as the exact small values: ¬ Ramsey 5 5 42.
  The colouring is Exoo's (Exoo42.lean), extended by "blue" outside 0..41 so that
  it is symmetric on all naturals.
-/
import RamseyCore.Exact
import RamseyCore.Exoo42
namespace RamseyCore

def exooR (i j : Nat) : Bool := if i < 42 ∧ j < 42 then exoo42 i j else false

theorem exooR_symm : Symm exooR := by
  intro i j
  unfold exooR
  by_cases hi : i < 42 <;> by_cases hj : j < 42 <;> simp [hi, hj]
  have h := exoo42_symm
  simp only [List.all_eq_true, List.mem_range] at h
  have := h i hi j hj
  simpa using this

theorem exooR_red : noClique5 exooR 42 := chk5p_sound _ _ (by decide +kernel)
theorem exooR_blue : noClique5 (blue exooR) 42 := chk5p_sound _ _ (by decide +kernel)

/-- R(5,5) > 42 -/
theorem R55_not_42 : ¬ Ramsey 5 5 42 :=
  not_ramsey 5 5 42 exooR exooR_symm (no5 _ _ exooR_red) (noBlue_of _ _ _ (no5 _ _ exooR_blue))

end RamseyCore
