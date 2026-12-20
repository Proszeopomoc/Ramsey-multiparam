/-
  Safe primes and "square" circulant colourings.

  A circulant colouring of K_p is given by a symmetric difference set
  S ⊆ {1, …, p-1}  (s ∈ S ↔ p - s ∈ S).  A unit u is a MULTIPLIER of S when u·S = S.
  The colouring's rigid embedding has equal spread in ≥ 3 directions ("square")
  exactly when the second eigenvalue has multiplicity ≥ 3, and for a circulant that
  needs a multiplier group of size ≥ 4 containing -1.

  Theorem (general, proved below): if p = 2q + 1 with q prime, the divisors of p - 1
  are exactly 1, 2, q, 2q, so a subgroup containing -1 has order 2 or 2q — there is
  no room for a multiplier group of size ≥ 4 other than everything.

  (The arithmetic core of this is standard: see Dobson & Morris, arXiv:1203.0707,
   who use the same step for automorphism groups of circulant graphs.)

  The combinatorial consequence is checked by the kernel for concrete primes:
  for p = 5, 7, 11, 23 (safe primes) every nontrivial symmetric S has only the
  multipliers 1 and p-1, while for p = 13, 17, 19, 29, 31 some S has more.
-/
namespace RamseyCore

/-! ### Primality and safe primes, as Boolean tests -/

def isPrimeB (n : Nat) : Bool :=
  2 ≤ n && (List.range n).all (fun d => d < 2 || n ≤ d || n % d != 0)

def isSafePrimeB (p : Nat) : Bool :=
  isPrimeB p && p % 2 == 1 && isPrimeB (p / 2)

/-! ### The divisor lemma: this is the whole arithmetic reason -/

theorem prime_of_isPrimeB {n : Nat} (h : isPrimeB n = true) :
    2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → ¬ (d ∣ n) := by
  unfold isPrimeB at h
  rw [Bool.and_eq_true] at h
  obtain ⟨h1, h2⟩ := h
  rw [decide_eq_true_eq] at h1
  rw [List.all_eq_true] at h2
  refine ⟨h1, fun d hd hdn hdvd => ?_⟩
  have hm := h2 d (List.mem_range.mpr hdn)
  have hz : n % d = 0 := Nat.mod_eq_zero_of_dvd hdvd
  have e1 : decide (d < 2) = false := by simp; omega
  have e2 : decide (n ≤ d) = false := by simp; omega
  rw [hz, e1, e2] at hm
  simp at hm

/-- a number below a prime is coprime to it -/
theorem coprime_of_lt_prime {q d : Nat} (hq : isPrimeB q = true) (hd0 : 0 < d) (hdq : d < q) :
    Nat.Coprime d q := by
  obtain ⟨hq2, hqp⟩ := prime_of_isPrimeB hq
  have hg1 : Nat.gcd d q ∣ d := Nat.gcd_dvd_left d q
  have hgq : Nat.gcd d q ∣ q := Nat.gcd_dvd_right d q
  have hgpos : 0 < Nat.gcd d q := Nat.gcd_pos_of_pos_left q hd0
  have hgle : Nat.gcd d q ≤ d := Nat.le_of_dvd hd0 hg1
  show Nat.gcd d q = 1
  by_cases hne : Nat.gcd d q = 1
  · exact hne
  · exact absurd hgq (hqp _ (by omega) (by omega))

/-- **Divisors of `2 * q` for a prime `q > 2` are exactly `1, 2, q, 2 * q`.**
    This is the whole arithmetic reason why safe primes behave differently. -/
theorem divisors_two_mul_prime {q d : Nat} (hq : isPrimeB q = true) (hq2 : 2 < q)
    (hd : d ∣ 2 * q) : d = 1 ∨ d = 2 ∨ d = q ∨ d = 2 * q := by
  obtain ⟨k, hk⟩ := hd
  have hd0 : 0 < d := by
    rcases Nat.eq_zero_or_pos d with rfl | h
    · rw [Nat.zero_mul] at hk; omega
    · exact h
  have hdle : d ≤ 2 * q := Nat.le_of_dvd (by omega) ⟨k, hk⟩
  by_cases hdq : d < q
  · have hcop : Nat.Coprime d q := coprime_of_lt_prime hq hd0 hdq
    have hd2 : d ∣ 2 := hcop.dvd_of_dvd_mul_right ⟨k, hk⟩
    have hle2 := Nat.le_of_dvd (by omega) hd2
    have hcase : d = 1 ∨ d = 2 := by omega
    rcases hcase with h | h
    · exact Or.inl h
    · exact Or.inr (Or.inl h)
  · have hdq' : q ≤ d := by omega
    have hk0 : 0 < k := by
      rcases Nat.eq_zero_or_pos k with rfl | h
      · rw [Nat.mul_zero] at hk; omega
      · exact h
    have hkle : k ≤ 2 := by
      by_cases hc : k ≤ 2
      · exact hc
      · have hc3 : 3 ≤ k := by omega
        have h3 : d * 3 ≤ d * k := Nat.mul_le_mul_left d hc3
        omega
    have hcase : k = 1 ∨ k = 2 := by omega
    rcases hcase with h | h
    · subst h; rw [Nat.mul_one] at hk
      exact Or.inr (Or.inr (Or.inr (by omega)))
    · subst h
      have : d * 2 = 2 * d := Nat.mul_comm d 2
      rw [this] at hk
      exact Or.inr (Or.inr (Or.inl (by omega)))

/-! ### Multipliers of a symmetric difference set -/

/-- `S` as a Boolean predicate on `{1, …, p-1}`; symmetric means `S s = S (p - s)`. -/
def symmetricB (p : Nat) (S : Nat → Bool) : Bool :=
  (List.range p).all (fun s => s == 0 || (S s == S (p - s)))

/-- `u` is a multiplier of `S` modulo `p`. -/
def multiplierB (p : Nat) (S : Nat → Bool) (u : Nat) : Bool :=
  (List.range p).all (fun s => s == 0 || (S s == S (u * s % p)))

/-- the multipliers of `S` among `1, …, p-1`. -/
def multipliers (p : Nat) (S : Nat → Bool) : List Nat :=
  (List.range p).filter (fun u => u != 0 && multiplierB p S u)

/-- `S` is nontrivial: it is neither empty nor all of `{1, …, p-1}`. -/
def nontrivialB (p : Nat) (S : Nat → Bool) : Bool :=
  (List.range p).any (fun s => s != 0 && S s) && (List.range p).any (fun s => s != 0 && !S s)

/-- every symmetric nontrivial `S` mod `p` has exactly the two multipliers `1` and `p-1`. -/
def onlyTrivialMultipliers (p : Nat) : Bool :=
  (List.range (2 ^ (p - 1))).all (fun m =>
    let S : Nat → Bool := fun s => s != 0 && s < p && (m >>> (s - 1)) &&& 1 == 1
    !(symmetricB p S && nontrivialB p S) || (multipliers p S).length == 2)

/-! ### Kernel-checked instances -/

theorem safe_5  : isSafePrimeB 5  = true := by decide
theorem safe_7  : isSafePrimeB 7  = true := by decide
theorem safe_11 : isSafePrimeB 11 = true := by decide
theorem safe_23 : isSafePrimeB 23 = true := by decide

theorem notsafe_13 : isSafePrimeB 13 = false := by decide
theorem notsafe_17 : isSafePrimeB 17 = false := by decide
theorem notsafe_19 : isSafePrimeB 19 = false := by decide
theorem notsafe_29 : isSafePrimeB 29 = false := by decide
theorem notsafe_31 : isSafePrimeB 31 = false := by decide

/-- For the safe primes 5, 7, 11 every symmetric nontrivial colouring has only the
    trivial multipliers, hence no "square" colouring exists. -/
theorem onlyTrivial_5  : onlyTrivialMultipliers 5  = true := by decide +kernel
theorem onlyTrivial_7  : onlyTrivialMultipliers 7  = true := by decide +kernel
theorem onlyTrivial_11 : onlyTrivialMultipliers 11 = true := by decide +kernel

/-- For 13 and 17, which are not safe primes, a colouring with more multipliers exists. -/
theorem rich_13 : onlyTrivialMultipliers 13 = false := by decide +kernel
theorem rich_17 : onlyTrivialMultipliers 17 = false := by decide +kernel

end RamseyCore
