import Mathlib
namespace PartitionInteraction
def P (k a : ℤ) := a * (k-a)
theorem imbalance (k a : ℤ) : 4 * P k a = k^2 - (k-2*a)^2 := by
  unfold P
  ring
theorem symmetry (k a : ℤ) : P k a = P k (k-a) := by
  unfold P
  ring
theorem bound (k a : ℤ) : 4 * P k a ≤ k^2 := by
  rw [imbalance]
  nlinarith [sq_nonneg (k-2*a)]
theorem even_max (m : ℤ) : P (2*m) m = m^2 := by
  unfold P
  ring
theorem odd_balanced (m : ℤ) : P (2*m+1) m = m*(m+1) := by
  unfold P
  ring
theorem pair_interaction (s t a b : ℤ) :
    16 * P s a * P t b =
      (s^2-(s-2*a)^2)*(t^2-(t-2*b)^2) := by
  unfold P
  ring
end PartitionInteraction
/- Computed partition spectra (k, unique unordered splits, max, sum):
2 | 1 | 1 | 1
3 | 2 | 2 | 2
4 | 3, 4 | 4 | 7
5 | 4, 6 | 6 | 10
6 | 5, 8, 9 | 9 | 22
7 | 6, 10, 12 | 12 | 28
8 | 7, 12, 15, 16 | 16 | 50
9 | 8, 14, 18, 20 | 20 | 60
10 | 9, 16, 21, 24, 25 | 25 | 95
These identities do not determine Ramsey numbers. In particular P is a smooth quadratic with parity correction, not a primality detector. A model D(s,t)=f(s)*f(t) is already excluded by the known 2x2 determinant 8. No Lean compilation performed.
-/