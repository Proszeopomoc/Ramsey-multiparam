import RamseyCore.C1Algebra

/-!
  Globalna tożsamość zliczająca (McKay–Radziszowski 1997, przypadek m = 2 ich Twierdzenia 2.2; tu dowód Claude w Lean 4 core).

  Dla dowolnej symetrycznej relacji `red` i listy wierzchołków V o długości n:
    Σ_v 2e(F⁻_v) + 2 Σ_x d_x² = n Σ_x d_x + Σ_v 2e(F⁺_v),
  gdzie d_x to czerwony stopień, F⁺_v / F⁻_v to czerwone krawędzie w czerwonym / niebieskim sąsiedztwie v.
  Równoważnie (przy ∑ d = 2e): Σ_v 2e(F⁻_v) = Σ_v [d_v (n − 2 d_v) + 2e(F⁺_v)].
  Wszystko liczone parami uporządkowanymi (stąd czynnik 2); lista nie musi być bez powtórzeń.
-/

namespace RamseyCore

def ib (b : Bool) : Nat := if b then 1 else 0

/-- czerwony stopień x w V -/
def stopR (red : Nat → Nat → Bool) (V : List Nat) (x : Nat) : Nat := (V.map (fun v => ib (v != x && red v x))).sum

/-- 2e(F⁺_v): uporządkowane czerwone pary w czerwonym sąsiedztwie v -/
def eP (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) : Nat :=
  (V.map (fun x => (V.map (fun y => ib (x != y && x != v && y != v && red v x && red v y && red x y))).sum)).sum

/-- 2e(F⁻_v): uporządkowane czerwone pary w niebieskim sąsiedztwie v -/
def eM (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) : Nat :=
  (V.map (fun x => (V.map (fun y => ib (x != y && x != v && y != v && !red v x && !red v y && red x y))).sum)).sum

theorem suma_ib_mul {α : Type} (p : α → Bool) (f : α → Nat) : ∀ L : List α,
    (L.map (fun x => ib (p x) * f x)).sum = (L.map (fun x => if p x then f x else 0)).sum
  | [] => rfl
  | a :: L => by simp only [List.map_cons, List.sum_cons, suma_ib_mul p f L]; unfold ib; split <;> simp

/-- **tożsamość zliczająca (m = 2)** -/
theorem tozsamosc2 {red : Nat → Nat → Bool} (hs : Symm red) (V : List Nat) :
    (V.map (eM red V)).sum + 2 * (V.map (fun x => stopR red V x * stopR red V x)).sum =
      V.length * (V.map (stopR red V)).sum + (V.map (eP red V)).sum := by
  -- punktowo dla ustalonej uporządkowanej pary (x, y) i wierzchołka v
  have pkt : ∀ x y v : Nat, ib (x != y && red x y) * ib (x != y && x != v && y != v && !red v x && !red v y && red x y)
      + ib (x != y && red x y) * ib (v != x && red v x) + ib (x != y && red x y) * ib (v != y && red v y)
      = ib (x != y && red x y) + ib (x != y && red x y) * ib (x != y && x != v && y != v && red v x && red v y && red x y) := by
    intro x y v
    unfold ib
    by_cases hxy : x = y
    · subst hxy; simp
    · by_cases hr : red x y = true
      · have hyx : red y x = true := by rw [hs]; exact hr
        by_cases hvx : v = x
        · subst hvx; simp [hxy, hr, hyx, Ne.symm hxy]
        · by_cases hvy : v = y
          · subst hvy; simp [hxy, hr, hyx, Ne.symm hxy, hvx]
          · have h1 : red x v = red v x := hs x v
            cases h2 : red v x <;> cases h3 : red v y <;> simp [hxy, hr, hvx, hvy, Ne.symm hvx, Ne.symm hvy, h2, h3]
      · have : red x y = false := by cases h : red x y; rfl; exact absurd h hr
        simp [this]
  -- sumowanie po v, potem po x, y
  have hsum : ∀ x y : Nat,
      ib (x != y && red x y) * (V.map (fun v => ib (x != y && x != v && y != v && !red v x && !red v y && red x y))).sum
      + ib (x != y && red x y) * stopR red V x + ib (x != y && red x y) * stopR red V y
      = ib (x != y && red x y) * V.length
        + ib (x != y && red x y) * (V.map (fun v => ib (x != y && x != v && y != v && red v x && red v y && red x y))).sum := by
    intro x y
    unfold stopR
    rw [← suma_mul_c, ← suma_mul_c, ← suma_mul_c, ← suma_mul_c, ← suma_dod, ← suma_dod]
    have hc : ib (x != y && red x y) * V.length = (V.map (fun _ => ib (x != y && red x y))).sum := by
      rw [suma_stala', Nat.mul_comm]
    rw [hc, ← suma_dod]
    exact suma_eq _ _ _ (fun v _ => pkt x y v)
  -- sumy po wszystkich (x, y)
  have big := suma_eq (fun x => (V.map (fun y =>
      ib (x != y && red x y) * (V.map (fun v => ib (x != y && x != v && y != v && !red v x && !red v y && red x y))).sum
      + ib (x != y && red x y) * stopR red V x + ib (x != y && red x y) * stopR red V y)).sum)
    (fun x => (V.map (fun y => ib (x != y && red x y) * V.length
        + ib (x != y && red x y) * (V.map (fun v => ib (x != y && x != v && y != v && red v x && red v y && red x y))).sum)).sum) V
    (fun x _ => suma_eq _ _ _ (fun y _ => hsum x y))
  simp only [suma_dod] at big
  -- rozpoznanie składników
  have ib_abs : ∀ x y v : Nat, ib (x != y && red x y) * ib (x != y && x != v && y != v && !red v x && !red v y && red x y)
      = ib (x != y && x != v && y != v && !red v x && !red v y && red x y) := by
    intro x y v; unfold ib; cases hxy : (x != y) <;> cases hr : red x y <;> simp [hxy, hr]
  have ib_absP : ∀ x y v : Nat, ib (x != y && red x y) * ib (x != y && x != v && y != v && red v x && red v y && red x y)
      = ib (x != y && x != v && y != v && red v x && red v y && red x y) := by
    intro x y v; unfold ib; cases hxy : (x != y) <;> cases hr : red x y <;> simp [hxy, hr]
  -- składnik eM
  have tM : (V.map (fun x => (V.map (fun y => ib (x != y && red x y) *
      (V.map (fun v => ib (x != y && x != v && y != v && !red v x && !red v y && red x y))).sum)).sum)).sum
      = (V.map (eM red V)).sum := by
    rw [suma_eq _ (fun x => (V.map (fun y => (V.map (fun v =>
      ib (x != y && x != v && y != v && !red v x && !red v y && red x y))).sum)).sum) _ (fun x _ =>
        suma_eq _ _ _ (fun y _ => by rw [← suma_mul_c]; exact suma_eq _ _ _ (fun v _ => ib_abs x y v)))]
    unfold eM
    rw [suma_eq _ (fun x => (V.map (fun v => (V.map (fun y =>
      ib (x != y && x != v && y != v && !red v x && !red v y && red x y))).sum)).sum) _ (fun x _ => suma_zamiana _ _ _)]
    rw [suma_zamiana]
  have tP : (V.map (fun x => (V.map (fun y => ib (x != y && red x y) *
      (V.map (fun v => ib (x != y && x != v && y != v && red v x && red v y && red x y))).sum)).sum)).sum
      = (V.map (eP red V)).sum := by
    rw [suma_eq _ (fun x => (V.map (fun y => (V.map (fun v =>
      ib (x != y && x != v && y != v && red v x && red v y && red x y))).sum)).sum) _ (fun x _ =>
        suma_eq _ _ _ (fun y _ => by rw [← suma_mul_c]; exact suma_eq _ _ _ (fun v _ => ib_absP x y v)))]
    unfold eP
    rw [suma_eq _ (fun x => (V.map (fun v => (V.map (fun y =>
      ib (x != y && x != v && y != v && red v x && red v y && red x y))).sum)).sum) _ (fun x _ => suma_zamiana _ _ _)]
    rw [suma_zamiana]
  -- stopień jako suma po y
  have degx : ∀ x : Nat, (V.map (fun y => ib (x != y && red x y))).sum = stopR red V x := by
    intro x; unfold stopR; apply suma_eq; intro y _
    unfold ib; rw [hs x y]; cases h : (x != y) <;> cases h' : (y != x) <;> simp_all [bne_iff_ne, ne_eq] <;> omega
  have t1 : (V.map (fun x => (V.map (fun y => ib (x != y && red x y) * stopR red V x)).sum)).sum
      = (V.map (fun x => stopR red V x * stopR red V x)).sum := by
    apply suma_eq; intro x _
    rw [suma_eq _ (fun y => stopR red V x * ib (x != y && red x y)) _ (fun y _ => Nat.mul_comm _ _), suma_mul_c, degx]
  have t2 : (V.map (fun x => (V.map (fun y => ib (x != y && red x y) * stopR red V y)).sum)).sum
      = (V.map (fun x => stopR red V x * stopR red V x)).sum := by
    rw [suma_zamiana]
    apply suma_eq; intro y _
    have : ∀ x, ib (x != y && red x y) = ib (y != x && red y x) := by
      intro x; unfold ib; rw [hs x y]; cases h : (x != y) <;> cases h' : (y != x) <;> simp_all [bne_iff_ne, ne_eq] <;> omega
    rw [suma_eq _ (fun x => stopR red V y * ib (y != x && red y x)) _ (fun x _ => by rw [this, Nat.mul_comm]), suma_mul_c, degx]
  have t3 : (V.map (fun x => (V.map (fun y => ib (x != y && red x y) * V.length)).sum)).sum
      = V.length * (V.map (stopR red V)).sum := by
    rw [← suma_mul_c]; apply suma_eq; intro x _
    rw [suma_eq _ (fun y => V.length * ib (x != y && red x y)) _ (fun y _ => Nat.mul_comm _ _), suma_mul_c, degx]
  rw [tM, t1, t2, t3, tP] at big
  omega

end RamseyCore
