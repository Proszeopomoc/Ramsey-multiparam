import Mathlib

namespace MixedInteraction

def D (R : ℕ → ℕ → ℤ) (s t : ℕ) : ℤ :=
  R (s+1) (t+1) - R s (t+1) - R (s+1) t + R s t

theorem symmetric (R : ℕ → ℕ → ℤ)
    (h : ∀ s t, R s t = R t s) (s t : ℕ) :
    D R s t = D R t s := by
  unfold D
  rw [h (s+1) (t+1), h s (t+1), h (s+1) t, h s t]
  ring

theorem local_reconstruction (R : ℕ → ℕ → ℤ) (s t : ℕ) :
    R (s+1) (t+1) = D R s t + R s (t+1) + R (s+1) t - R s t := by
  unfold D
  ring

theorem upper_bound (R : ℕ → ℕ → ℤ) (s t : ℕ)
    (h : R (s+1) (t+1) ≤ R s (t+1) + R (s+1) t) :
    D R s t ≤ R s t := by
  unfold D
  linarith

theorem target_reduction (R : ℕ → ℕ → ℤ)
    (h44 : R 4 4 = 18) (h45 : R 4 5 = 25) (h54 : R 5 4 = 25) :
    D R 4 4 = 11 ↔ R 5 5 = 43 := by
  unfold D
  norm_num [h44, h45, h54]
  omega

end MixedInteraction
