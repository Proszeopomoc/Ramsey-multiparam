import Mathlib

namespace VertexInteractionSlack

-- a = R(s-1,t), b = R(s,t-1), n = graph order, d = vertex degree.
def redSlack (a d : ℤ) := a - 1 - d
def blueSlack (b n d : ℤ) := b - n + d

theorem slack_sum (a b n d : ℤ) :
    redSlack a d + blueSlack b n d = a + b - n - 1 := by
  unfold redSlack blueSlack
  ring

theorem slack_nonneg (a b n d : ℤ)
    (h₁ : d ≤ a - 1) (h₂ : n - 1 - d ≤ b - 1) :
    0 ≤ redSlack a d ∧ 0 ≤ blueSlack b n d := by
  unfold redSlack blueSlack
  constructor <;> omega

theorem target43 (d : ℤ) (h₁ : d ≤ 24) (h₂ : 18 ≤ d) :
    0 ≤ redSlack 25 d ∧ 0 ≤ blueSlack 25 43 d ∧
    redSlack 25 d + blueSlack 25 43 d = 6 := by
  unfold redSlack blueSlack
  omega

theorem odd_regular_impossible (n d m : ℤ)
    (hn : n % 2 = 1) (hd : d % 2 = 1)
    (h : n*d = 2*m) : False := by
  have hh := Int.mul_emod n d 2
  rw [hn, hd] at hh
  omega

end VertexInteractionSlack

/- Literature checked 2026-12-24:
Burr, Erdos, Faudree, Schelp, On the Difference between Consecutive Ramsey Numbers (1989):
https://users.renyi.hu/~p_erdos/1989-21.pdf
McKay, Radziszowski, Subgraph Counting Identities and Ramsey Numbers:
https://users.cecs.anu.edu.au/~bdm/papers/r55.pdf
Angeltveit, McKay, R(5,5)<=46 (2026):
https://doi.org/10.1002/jgt.70029
Degree slack is an algebraic restatement of standard neighborhood bounds,
not a new Ramsey bound. For n=R(s,t)-1 its sum equals recurrence deficit E.
No identical independent mixed-difference generator identified in this limited search.
Lean compilation not performed. Graph degree hypotheses are assumed, not formalized here.
-/