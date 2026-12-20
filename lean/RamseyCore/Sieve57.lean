/-
  Second rung of the sieve:  R(5,5) ≤ 57, from scratch (pure counting).

  Key lemma (rigidity at the border): a colouring of 28 vertices with no red K4 and no
  blue K5 has at most 181 red edges (362 ordered pairs).  Proof: red degrees are ≤ 13
  (R(3,5)=14); 182 edges force every degree to be 13 (handshake); then each red
  neighbourhood is 4-regular in red (≤ 4 by R(2,5)=5, ≥ 4 since blue ≤ 8 by R(3,4)=9),
  so there would be 28·26/3 red triangles — not an integer.

  With this, the first sieve (Goodman + edge window) is no longer tight at n = 57.
-/
import RamseyCore.Sieve
namespace RamseyCore

/-! ### Sums over lists -/

def ls : List Nat → (Nat → Int) → Int
  | [], _ => 0
  | x :: V, g => g x + ls V g

@[simp] theorem ls_nil (g : Nat → Int) : ls [] g = 0 := rfl
@[simp] theorem ls_cons (x : Nat) (V : List Nat) (g : Nat → Int) : ls (x :: V) g = g x + ls V g := rfl

theorem ls_append (V W : List Nat) (g : Nat → Int) : ls (V ++ W) g = ls V g + ls W g := by
  induction V with
  | nil => simp
  | cons x V ih => simp [ih]; omega

theorem ls_add (V : List Nat) (f g : Nat → Int) : ls V (fun x => f x + g x) = ls V f + ls V g := by
  induction V with
  | nil => simp
  | cons x V ih => simp [ih]; omega

theorem ls_smul (V : List Nat) (k : Int) (g : Nat → Int) : ls V (fun x => k * g x) = k * ls V g := by
  induction V with
  | nil => simp
  | cons x V ih => simp [ih, Int.mul_add]

theorem ls_ext (V : List Nat) (f g : Nat → Int) (h : ∀ x ∈ V, f x = g x) : ls V f = ls V g := by
  induction V with
  | nil => rfl
  | cons x V ih =>
    simp only [ls_cons]
    rw [h x (by simp), ih (fun y hy => h y (by simp [hy]))]

theorem ls_mono (V : List Nat) (f g : Nat → Int) (h : ∀ x ∈ V, f x ≤ g x) : ls V f ≤ ls V g := by
  induction V with
  | nil => simp
  | cons x V ih =>
    simp only [ls_cons]
    have := h x (by simp); have := ih (fun y hy => h y (by simp [hy])); omega

theorem ls_const (V : List Nat) (k : Int) : ls V (fun _ => k) = V.length * k := by
  induction V with
  | nil => simp
  | cons x V ih => simp [ih, Int.add_mul]; omega

theorem ls_filter (V : List Nat) (p : Nat → Bool) (g : Nat → Int) :
    ls V (fun x => if p x then g x else 0) = ls (V.filter p) g := by
  induction V with
  | nil => simp
  | cons x V ih => cases h : p x <;> simp [h, ih, List.filter_cons]

theorem ls_count (V : List Nat) (p : Nat → Bool) :
    ls V (fun x => if p x then 1 else 0) = ((V.filter p).length : Int) := by
  rw [ls_filter, ls_const]; simp

theorem ls_range (n : Nat) (g : Nat → Int) : sumTo n g = ls (List.range n) g := by
  induction n with
  | zero => rfl
  | succ n ih => simp [sumTo, List.range_succ, ls_append, ih]

theorem ls_zero_of_nonneg (V : List Nat) (g : Nat → Int) (h0 : ∀ x ∈ V, 0 ≤ g x)
    (hs : ls V g = 0) : ∀ x ∈ V, g x = 0 := by
  induction V with
  | nil => simp
  | cons y V ih =>
    simp only [ls_cons] at hs
    have hy := h0 y (by simp)
    have hV : 0 ≤ ls V g := by
      have := ls_mono V (fun _ => 0) g (fun x hx => h0 x (by simp [hx])); simp [ls_const] at this; exact this
    intro x hx; simp at hx
    rcases hx with rfl | hx
    · omega
    · exact ih (fun z hz => h0 z (by simp [hz])) (by omega) x hx

theorem sumDeg_ls (red : Nat → Nat → Bool) (L M : List Nat) :
    (sumDeg red L M : Int) = ls M (fun v => (rdeg red L v : Int)) := by
  induction M with
  | nil => rfl
  | cons v M ih => simp [sumDeg, ih]

/-! ### Ordered triangle sums are divisible by 3 -/

theorem ls3_dvd (f : Nat → Nat → Nat → Int) (h1 : ∀ a b c, f a b c = f b a c)
    (h2 : ∀ a b c, f a b c = f a c b) (hd : ∀ a c, f a a c = 0) :
    ∀ V : List Nat, (3 : Int) ∣ ls V (fun a => ls V (fun b => ls V (fun c => f a b c))) := by
  have z2 : ∀ a c, f a c a = 0 := fun a c => by rw [h2]; exact hd a c
  have z3 : ∀ a c, f c a a = 0 := fun a c => by rw [h1, h2]; exact hd a c
  intro V
  induction V with
  | nil => simp
  | cons x V ih =>
    obtain ⟨q, hq⟩ := ih
    let Q := ls V (fun a => ls V (fun b => f a b x))
    refine ⟨q + Q, ?_⟩
    simp only [ls_cons, ls_add]
    have e1 : ls V (fun b => ls V (fun c => f x b c)) = Q :=
      ls_ext _ _ _ (fun b _ => ls_ext _ _ _ (fun c _ => by rw [h1, h2]))
    have e2 : ls V (fun a => ls V (fun c => f a x c)) = Q :=
      ls_ext _ _ _ (fun a _ => ls_ext _ _ _ (fun c _ => by rw [h2]))
    have e3 : ls V (fun b => f x b x) = 0 := by
      rw [ls_ext _ _ (fun _ => 0) (fun b _ => z2 x b), ls_const]; simp
    have e4 : ls V (fun c => f x x c) = 0 := by
      rw [ls_ext _ _ (fun _ => 0) (fun c _ => hd x c), ls_const]; simp
    have e5 : ls V (fun a => f a x x) = 0 := by
      rw [ls_ext _ _ (fun _ => 0) (fun a _ => z3 x a), ls_const]; simp
    rw [e1, e2, e3, e4, e5, hd x x]
    show _ = 3 * (q + ls V (fun a => ls V (fun b => f a b x)))
    omega

theorem bne_symm (a b : Nat) : (a != b) = (b != a) := by
  by_cases h : a = b
  · subst h; rfl
  · rw [bne_iff_ne.mpr h, bne_iff_ne.mpr (fun e => h e.symm)]

theorem R3_sym1 (red : Nat → Nat → Bool) (hs : Symm red) (a b c : Nat) :
    R3 red a b c = R3 red b a c := by
  unfold R3 distinct3
  rw [bne_symm a b, hs a b]
  cases (b != a) <;> cases (a != c) <;> cases (b != c) <;> cases red b a <;> cases red a c <;>
    cases red b c <;> rfl

theorem R3_sym2 (red : Nat → Nat → Bool) (hs : Symm red) (a b c : Nat) :
    R3 red a b c = R3 red a c b := by
  unfold R3 distinct3
  rw [bne_symm b c, hs b c]
  cases (a != b) <;> cases (a != c) <;> cases (c != b) <;> cases red a b <;> cases red a c <;>
    cases red c b <;> rfl

theorem R3_diag (red : Nat → Nat → Bool) (a c : Nat) : R3 red a a c = 0 := by
  simp [R3, distinct3]

/-! ### Triangles at a vertex = red edges inside its red neighbourhood -/

def Nb (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) : List Nat :=
  V.filter (fun x => x != v && red v x)

theorem R3_nb (red : Nat → Nat → Bool) (v u w : Nat) :
    R3 red v u w = if (u != v && red v u) then
      (if (w != v && red v w) then (if (w != u && red u w) then 1 else 0) else 0) else 0 := by
  unfold R3 distinct3
  rw [bne_symm v u, bne_symm v w, bne_symm u w]
  cases (u != v) <;> cases (w != v) <;> cases (w != u) <;> cases red v u <;> cases red v w <;>
    cases red u w <;> rfl

theorem tri_at (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) :
    ls V (fun u => ls V (fun w => R3 red v u w)) = (sumDeg red (Nb red V v) (Nb red V v) : Int) := by
  rw [sumDeg_ls]
  have : ∀ u, ls V (fun w => R3 red v u w) =
      if (u != v && red v u) then (rdeg red (Nb red V v) u : Int) else 0 := by
    intro u
    simp only [R3_nb]
    cases h : (u != v && red v u)
    · simp [ls_const]
    · simp only [ite_true]
      rw [ls_filter V (fun w => w != v && red v w) (fun w => if (w != u && red u w) then 1 else 0),
        ls_count]
      rfl
  rw [ls_ext _ _ _ (fun u _ => this u), ls_filter]
  rfl

/-! ### Rigidity lemma: (4,5)-colourings of 28 vertices have ≤ 181 red edges -/

theorem nb_nodup (red : Nat → Nat → Bool) (V : List Nat) (hV : V.Nodup) (v : Nat) :
    (Nb red V v).Nodup := nodup_filter _ V hV

theorem nb_mem {red : Nat → Nat → Bool} {V : List Nat} {v u : Nat} (h : u ∈ Nb red V v) :
    u ∈ V ∧ u ≠ v ∧ red v u = true := by
  have := List.mem_filter.mp h; simp at this; exact ⟨this.1, this.2.1, this.2.2⟩

theorem nb_noRed (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (v : Nat) (hv : v ∈ V)
    (k : Nat) (hr : ¬ HasRed red V (k + 1)) : ¬ HasRed red (Nb red V v) k := by
  rintro ⟨S, hsub, hlen, hc⟩
  apply hr
  refine ⟨v :: S, ?_, by simp [hlen], extend_red red hs v S hc ?_ ?_⟩
  · intro x hx; simp at hx; rcases hx with rfl | hx
    · exact hv
    · exact (nb_mem (hsub x hx)).1
  · intro hm; exact (nb_mem (hsub v hm)).2.1 rfl
  · intro x hx; exact (nb_mem (hsub x hx)).2.2

theorem nb_noBlue (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) (k : Nat)
    (hb : ¬ HasBlue red V k) : ¬ HasBlue red (Nb red V v) k := by
  rintro ⟨S, hsub, hlen, hc⟩
  exact hb ⟨S, fun x hx => (nb_mem (hsub x hx)).1, hlen, hc⟩

theorem rigid_45_28 (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hl : V.length = 28) (hr : ¬ HasRed red V 4) (hb : ¬ HasBlue red V 5) :
    sumDeg red V V ≤ 362 := by
  apply Nat.le_of_not_lt
  intro hlt
  -- every red degree is ≤ 13
  have hdeg : ∀ v ∈ V, rdeg red V v ≤ 13 := fun v hv => by
    have := red_degree_window 3 4 14 R35_le_14 red hs V hV hr hb v hv
    unfold rdeg; omega
  have hsum : (sumDeg red V V : Int) ≤ 364 := by
    rw [sumDeg_ls]
    have := ls_mono V (fun v => (rdeg red V v : Int)) (fun _ => 13)
      (fun v hv => by have := hdeg v hv; omega)
    rw [ls_const, hl] at this; simpa using this
  obtain ⟨e, he⟩ := handshake red hs V
  have h364 : sumDeg red V V = 364 := by omega
  -- hence every degree is exactly 13
  have hall : ∀ v ∈ V, rdeg red V v = 13 := by
    have hz := ls_zero_of_nonneg V (fun v => 13 - (rdeg red V v : Int))
      (fun v hv => by have := hdeg v hv; omega)
      (by
        have e1 : ls V (fun v => 13 - (rdeg red V v : Int)) =
            ls V (fun _ => 13) - ls V (fun v => (rdeg red V v : Int)) := by
          have := ls_add V (fun _ => (13:Int)) (fun v => - (rdeg red V v : Int))
          have e2 : ls V (fun v => - (rdeg red V v : Int)) = - ls V (fun v => (rdeg red V v : Int)) := by
            have := ls_smul V (-1) (fun v => (rdeg red V v : Int)); simpa using this
          rw [e2] at this; simpa [Int.sub_eq_add_neg] using this
        rw [e1, ls_const, hl, ← sumDeg_ls, h364]; rfl)
    intro v hv; have := hz v hv; omega
  -- each red neighbourhood is 4-regular in red
  have hnb : ∀ v ∈ V, sumDeg red (Nb red V v) (Nb red V v) = 52 := by
    intro v hv
    have hlenN : (Nb red V v).length = 13 := hall v hv
    have hreg : ∀ u ∈ Nb red V v, rdeg red (Nb red V v) u = 4 := by
      intro u hu
      obtain ⟨huV, huv, hvu⟩ := nb_mem hu
      have hred : red u v = true := by rw [hs]; exact hvu
      -- at most 4 common red neighbours
      have hc := red_edge_window 2 4 5 (ramsey_two 4) red hs V hV hr hb u v huV hv huv hred
      have hcomm : rdeg red (Nb red V v) u =
          (V.filter (fun x => x != u && x != v && red u x && red v x)).length := by
        unfold rdeg Nb
        rw [List.filter_filter]
        congr 1
        apply List.filter_congr
        intro x _
        cases (x != u) <;> cases (x != v) <;> cases red u x <;> cases red v x <;> rfl
      -- at most 8 blue neighbours inside the neighbourhood
      have hbl := blue_degree_window 2 4 9 R34_le_9 red hs (Nb red V v) (nb_nodup red V hV v)
        (nb_noRed red hs V v hv 3 hr) (nb_noBlue red V v 5 hb) u hu
      have hsplit := red_blue_split red (Nb red V v) u
      have hoth := len_others (Nb red V v) (nb_nodup red V hV v) u hu
      unfold rdeg at hcomm ⊢
      omega
    rw [sumDeg_const red _ _ 4 hreg, hlenN]
  -- count ordered red triangles in two ways
  have htot : ls V (fun v => ls V (fun u => ls V (fun w => R3 red v u w))) = 28 * 52 := by
    rw [ls_ext _ _ (fun _ => 52) (fun v hv => by rw [tri_at, hnb v hv]; rfl), ls_const, hl]; rfl
  have hdvd := ls3_dvd (R3 red) (R3_sym1 red hs) (R3_sym2 red hs) (R3_diag red) V
  rw [htot] at hdvd
  omega


theorem rigid_45_gen (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (d : Nat) (hl : V.length = d) (hd2 : d % 2 = 0) (hd3 : d % 3 ≠ 0) (hr : ¬ HasRed red V 4) (hb : ¬ HasBlue red V 5) :
    sumDeg red V V ≤ 13 * d - 2 := by
  apply Nat.le_of_not_lt
  intro hlt
  -- every red degree is ≤ 13
  have hdeg : ∀ v ∈ V, rdeg red V v ≤ 13 := fun v hv => by
    have := red_degree_window 3 4 14 R35_le_14 red hs V hV hr hb v hv
    unfold rdeg; omega
  have hsum : (sumDeg red V V : Int) ≤ 13 * d := by
    rw [sumDeg_ls]
    have := ls_mono V (fun v => (rdeg red V v : Int)) (fun _ => 13)
      (fun v hv => by have := hdeg v hv; omega)
    rw [ls_const, hl] at this
    have h2 : (sumDeg red V V : Int) ≤ (d : Int) * 13 := by rw [sumDeg_ls]; exact this
    omega
  obtain ⟨e, he⟩ := handshake red hs V
  have hsumN : sumDeg red V V ≤ 13 * d := by
    omega
  have h364 : sumDeg red V V = 13 * d := by omega
  -- hence every degree is exactly 13
  have hall : ∀ v ∈ V, rdeg red V v = 13 := by
    have hz := ls_zero_of_nonneg V (fun v => 13 - (rdeg red V v : Int))
      (fun v hv => by have := hdeg v hv; omega)
      (by
        have e1 : ls V (fun v => 13 - (rdeg red V v : Int)) =
            ls V (fun _ => 13) - ls V (fun v => (rdeg red V v : Int)) := by
          have := ls_add V (fun _ => (13:Int)) (fun v => - (rdeg red V v : Int))
          have e2 : ls V (fun v => - (rdeg red V v : Int)) = - ls V (fun v => (rdeg red V v : Int)) := by
            have := ls_smul V (-1) (fun v => (rdeg red V v : Int)); simpa using this
          rw [e2] at this; simpa [Int.sub_eq_add_neg] using this
        rw [e1, ls_const, hl, ← sumDeg_ls, h364]
        omega)
    intro v hv; have := hz v hv; omega
  -- each red neighbourhood is 4-regular in red
  have hnb : ∀ v ∈ V, sumDeg red (Nb red V v) (Nb red V v) = 52 := by
    intro v hv
    have hlenN : (Nb red V v).length = 13 := hall v hv
    have hreg : ∀ u ∈ Nb red V v, rdeg red (Nb red V v) u = 4 := by
      intro u hu
      obtain ⟨huV, huv, hvu⟩ := nb_mem hu
      have hred : red u v = true := by rw [hs]; exact hvu
      -- at most 4 common red neighbours
      have hc := red_edge_window 2 4 5 (ramsey_two 4) red hs V hV hr hb u v huV hv huv hred
      have hcomm : rdeg red (Nb red V v) u =
          (V.filter (fun x => x != u && x != v && red u x && red v x)).length := by
        unfold rdeg Nb
        rw [List.filter_filter]
        congr 1
        apply List.filter_congr
        intro x _
        cases (x != u) <;> cases (x != v) <;> cases red u x <;> cases red v x <;> rfl
      -- at most 8 blue neighbours inside the neighbourhood
      have hbl := blue_degree_window 2 4 9 R34_le_9 red hs (Nb red V v) (nb_nodup red V hV v)
        (nb_noRed red hs V v hv 3 hr) (nb_noBlue red V v 5 hb) u hu
      have hsplit := red_blue_split red (Nb red V v) u
      have hoth := len_others (Nb red V v) (nb_nodup red V hV v) u hu
      unfold rdeg at hcomm ⊢
      omega
    rw [sumDeg_const red _ _ 4 hreg, hlenN]
  -- count ordered red triangles in two ways
  have htot : ls V (fun v => ls V (fun u => ls V (fun w => R3 red v u w))) = (d : Int) * 52 := by
    rw [ls_ext _ _ (fun _ => 52) (fun v hv => by rw [tri_at, hnb v hv]; rfl), ls_const, hl]
  have hdvd := ls3_dvd (R3 red) (R3_sym1 red hs) (R3_sym2 red hs) (R3_diag red) V
  rw [htot] at hdvd
  obtain ⟨k, hk⟩ := hdvd
  have : d % 3 = 0 := by omega
  exact hd3 this


/-! ### R(5,5) ≤ 57 -/

theorem tri_vertex (red : Nat → Nat → Bool) (hs : Symm red) (n : Nat)
    (hr : ¬ HasRed red (List.range n) 5) (hb : ¬ HasBlue red (List.range n) 5) (a : Nat) (ha : a < n) :
    (sumTo n fun b => sumTo n fun c => R3 red a b c) ≤ 13 * rdegN red n a := by
  unfold rdegN
  rw [← sumTo_smul]
  apply sumTo_mono; intro b hbn
  exact red_edge_tri red hs n hr hb a b ha hbn

theorem rdegN_len (red : Nat → Nat → Bool) (n a : Nat) :
    rdegN red n a = ((Nb red (List.range n) a).length : Int) := by
  unfold rdegN Nb
  rw [ls_range, ls_count]
  congr 3
  funext x; rw [bne_symm]

theorem sq_ge_one (e : Int) (h : e ≠ 0) : 1 ≤ e * e := by
  by_cases hp : 0 < e
  · have := Int.mul_self_le_mul_self (a := 1) (b := e) (by omega) (by omega); simpa using this
  · have := Int.mul_self_le_mul_self (a := 1) (b := -e) (by omega) (by omega)
    simpa [Int.neg_mul_neg] using this

theorem prod_bound (r : Int) (h : r ≠ 28) : r * (56 - r) ≤ 783 := by
  have e : r * (56 - r) = 784 - (r - 28) * (r - 28) := by
    simp only [Int.mul_sub, Int.sub_mul]
    rw [Int.mul_comm 28 r]
    omega
  have := sq_ge_one (r - 28) (by omega)
  omega

theorem T3_D3_57 : T3 57 D3 = 57 * 56 * 55 := by decide +kernel

/-- **R(5,5) ≤ 57**, from scratch: every 2-colouring of K57 has a monochromatic K5. -/
theorem R55_le_57 (red : Nat → Nat → Bool) (hs : Symm red) :
    HasRed red (List.range 57) 5 ∨ HasBlue red (List.range 57) 5 := by
  by_cases hr : HasRed red (List.range 57) 5
  · exact Or.inl hr
  by_cases hb : HasBlue red (List.range 57) 5
  · exact Or.inr hb
  exfalso
  have hsplit : T3 57 D3 = T3 57 (M red) + T3 57 (R3 red) + T3 57 (B3 red) := by
    rw [← T3_add, ← T3_add]; congr 1; funext a b c; exact split3 red a b c
  have hG := goodman 57 red hs
  have hB : T3 57 (B3 red) ≤ 13 * sumTo 57 (fun a => bdegN red 57 a) := by
    have e : B3 red = R3 (blue red) := funext fun a => funext fun b => funext fun c => B3_eq red a b c
    rw [e]
    have := tri_bound (blue red) (blue_symm red hs) 57 (noRed_blue red _ 5 hb) (noBlue_blue red _ 5 hr)
    have e2 : (fun a => rdegN (blue red) 57 a) = (fun a => bdegN red 57 a) := by
      funext a; unfold rdegN bdegN blue; rfl
    rw [e2] at this; exact this
  -- per-vertex bound
  have hv : ∀ a, a < 57 →
      (sumTo 57 fun b => sumTo 57 fun c => R3 red a b c) + 13 * bdegN red 57 a
        + 3 * (rdegN red 57 a * bdegN red 57 a) ≤ 3078 := by
    intro a ha
    have hrb := rdeg_add_bdeg red 57 a ha
    have hX := tri_vertex red hs 57 hr hb a ha
    have hbd : bdegN red 57 a = 56 - rdegN red 57 a := by omega
    rw [hbd]
    by_cases h28 : rdegN red 57 a = 28
    · -- rigidity in the red neighbourhood
      have hN : (Nb red (List.range 57) a).length = 28 := by
        have := rdegN_len red 57 a; omega
      have hmem : a ∈ List.range 57 := List.mem_range.mpr ha
      have hrig := rigid_45_28 red hs (Nb red (List.range 57) a)
        (nb_nodup red _ List.nodup_range a) hN
        (nb_noRed red hs _ a hmem 4 hr) (nb_noBlue red _ a 5 hb)
      have hXe : (sumTo 57 fun b => sumTo 57 fun c => R3 red a b c)
          = (sumDeg red (Nb red (List.range 57) a) (Nb red (List.range 57) a) : Int) := by
        rw [← tri_at, ls_range]
        apply ls_ext; intro b _; rw [ls_range]
      rw [h28]
      have : ((sumDeg red (Nb red (List.range 57) a) (Nb red (List.range 57) a) : Nat) : Int) ≤ 362 := by
        exact Int.ofNat_le.mpr hrig
      omega
    · have := prod_bound (rdegN red 57 a) h28
      omega
  have hsum : T3 57 (R3 red) + 13 * sumTo 57 (fun a => bdegN red 57 a)
      + 3 * sumTo 57 (fun a => rdegN red 57 a * bdegN red 57 a) ≤ 57 * 3078 := by
    have h1 := sumTo_mono 57 _ (fun _ => (3078 : Int)) hv
    rw [sumTo_const] at h1
    have h57 : ((57:Nat):Int) = 57 := rfl
    rw [h57] at h1
    unfold T3
    rw [← sumTo_smul, ← sumTo_smul, ← sumTo_add, ← sumTo_add]
    exact h1
  rw [T3_D3_57] at hsplit
  omega

end RamseyCore
