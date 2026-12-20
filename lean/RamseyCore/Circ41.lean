/-
  The largest Cayley (5,5)-colouring: a circulant on 41 points.

  Together with the exhaustive searches recorded in results/cayley_43_44_45.txt
  (no Cayley (5,5)-colouring on 42, 43, 44 or 45 points, all groups of each order)
  and the published bound R(5,5) <= 46, this witness pins the quantity

      Cay(5,5) = 41,

  the largest order carrying a Cayley colouring with no monochromatic K5.
  Only the witness below is machine-checked here; the exhaustive non-existence
  part is a computation outside Lean.
-/
import RamseyCore.Witnesses
namespace RamseyCore

/-- red distances of the circulant: {2,3,4,6,7,9,10,11,15,16} modulo 41 -/
def c41 : Nat → Nat → Bool := circ 41 [2,3,4,6,7,9,10,11,15,16]

/-- **R(5,5) > 41 by a circulant**: 20-regular in both colours, no monochromatic K5. -/
theorem R55_gt_41_circulant : noClique5 c41 41 ∧ noClique5 (blue c41) 41 :=
  ⟨chk5p_sound _ _ (by decide +kernel), chk5p_sound _ _ (by decide +kernel)⟩

end RamseyCore
