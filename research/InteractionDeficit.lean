import Mathlib

namespace InteractionDeficit

def D (R : ℕ → ℕ → ℤ) (s t : ℕ) : ℤ :=
  R (s+1) (t+1) - R s (t+1) - R (s+1) t + R s t

def E (R : ℕ → ℕ → ℤ) (s t : ℕ) : ℤ :=
  R s (t+1) + R (s+1) t - R (s+1) (t+1)

theorem decomposition (R : ℕ → ℕ → ℤ) (s t : ℕ) :
    D R s t = R s t - E R s t := by
  unfold D E
  ring

theorem deficit_nonneg (R : ℕ → ℕ → ℤ) (s t : ℕ)
    (h : R (s+1) (t+1) ≤ R s (t+1) + R (s+1) t) :
    0 ≤ E R s t := by
  unfold E
  linarith

theorem deficit_target (R : ℕ → ℕ → ℤ)
    (h45 : R 4 5 = 25) (h54 : R 5 4 = 25) :
    E R 4 4 = 7 ↔ R 5 5 = 43 := by
  unfold E
  rw [h45, h54]
  omega

theorem strict_deficit_bound (R : ℕ → ℕ → ℤ) (s t : ℕ)
    (h : R (s+1) (t+1) < R s (t+1) + R (s+1) t) :
    D R s t ≤ R s t - 1 := by
  unfold D
  omega

end InteractionDeficit

/- Shifted indexing: E R 4 4 denotes deficit at (5,5).
The strict bound is conditional; no parity theorem is proved here.
Control deficits at (3,3),(3,4),(3,5),(3,6),(3,7),(4,4),(4,5):
0,1,0,2,2,0,7.
At (5,5), deficit 7 is equivalent to R(5,5)=43, not an independent prediction.
Not compiled in this session. -/
