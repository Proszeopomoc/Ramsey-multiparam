import RamseyCore.C1Algebra

/-!
  C1: podniesienie granicy z 126 do **127** (analiza przypadku równości GPT, 31.12.2026; formalizacja Claude). Lean 4 core.

  Przy P = 126 wszystkie nierówności łańcucha z `c1_126` są równościami. Wtedy:
  * w każdym wierszu niebieskie krawędzie na R_a tworzą skojarzenie (`wiersz_2`: wierzchołek o ≥ 2 niebieskich sąsiadach
    w R_a daje |R_a| ≤ 2 + e_B(R_a));
  * żadna kolumna nie ma p ≥ 10, kolumny z p = 7 są izolowane we wszystkich swoich wierszach;
  * izolowanych wystąpień jest dokładnie Σ_a (6 − |R_a|) = 18, a trzy kolumny z p = 7 wymagają 21 — sprzeczność.
-/

namespace RamseyCore

/-- liczba niebieskich par wśród elementów spełniających q -/
def parQ (red : Nat → Nat → Bool) (q : Nat → Bool) (L : List Nat) : Nat :=
  ((paryL L).filter (fun e => !red e.1 e.2 && (q e.1 && q e.2))).length

theorem parQ_filtr {red : Nat → Nat → Bool} (q : Nat → Bool) : ∀ L : List Nat,
    parQ red q L = ((paryL (L.filter q)).filter (fun e => !red e.1 e.2)).length
  | [] => rfl
  | x :: L => by
    have ih := parQ_filtr (red := red) q L
    unfold parQ at *
    by_cases hq : q x = true
    · rw [List.filter_cons_of_pos hq]
      simp only [paryL, List.filter_append, List.length_append, List.filter_map, List.length_map, ih]
      congr 1
      rw [List.filter_filter]
      congr 1; apply List.filter_congr; intro y _; simp [Function.comp_def, hq, Bool.and_comm]
    · rw [List.filter_cons_of_neg hq]
      simp only [paryL, List.filter_append, List.length_append, List.filter_map, List.length_map, ih]
      have : (L.filter ((fun e => !red e.1 e.2 && (q e.1 && q e.2)) ∘ fun y => (x, y))) = [] := by
        apply List.filter_eq_nil_iff.mpr; intro y _; simp [Function.comp_def, hq]
      rw [this]; simp

theorem suma_perm {f : Nat → Nat} {L1 L2 : List Nat} (h : L1.Perm L2) : (L1.map f).sum = (L2.map f).sum := by
  induction h with
  | nil => rfl
  | cons x _ ih => simp [ih]
  | swap x y l => simp; omega
  | trans _ _ ih1 ih2 => omega

/-- 2 · (niebieskie pary wśród q) = suma niebieskich stopni wewnątrz R = L.filter q -/
theorem parQ_stopnie {red : Nat → Nat → Bool} (hs : Symm red) (q : Nat → Bool) {L : List Nat} (hL : L.Nodup) :
    2 * parQ red q L = ((L.filter q).map (fun i => dS red (L.filter q) i)).sum := by
  have h := suma_par hs (fun _ => 1) (L.filter q) (hL.sublist List.filter_sublist)
  simp only [Nat.mul_one] at h
  rw [suma_stala'] at h
  rw [parQ_filtr]; omega

theorem parQ_perm {red : Nat → Nat → Bool} (hs : Symm red) (q : Nat → Bool) {L1 L2 : List Nat} (hL1 : L1.Nodup)
    (h : L1.Perm L2) : parQ red q L1 = parQ red q L2 := by
  have hL2 : L2.Nodup := h.nodup_iff.mp hL1
  have e1 := parQ_stopnie hs q hL1
  have e2 := parQ_stopnie hs q hL2
  have hf := h.filter q
  have : ((L1.filter q).map (fun i => dS red (L1.filter q) i)).sum = ((L1.filter q).map (fun i => dS red (L2.filter q) i)).sum :=
    suma_eq _ _ _ (fun i _ => by unfold dS; exact (hf.filter _).length_eq)
  rw [this, suma_perm hf] at e1
  omega

/-- niebieski stopień u wewnątrz R = L.filter q -/
def stQ (red : Nat → Nat → Bool) (q : Nat → Bool) (L : List Nat) (u : Nat) : Nat :=
  (L.filter (fun j => q j && (j != u && !red u j))).length

/-- **wiersz_2**: jeśli u ∈ R ma co najmniej dwóch niebieskich sąsiadów w R, to |R| ≤ 2 + e_B(R) -/
theorem wiersz_2 {red : Nat → Nat → Bool} (hs : Symm red) {S : List Nat} (hSn : S.Nodup) (hS4 : ¬ HasRed red S 4)
    (q : Nat → Bool) {u : Nat} (hu : u ∈ S) (hqu : q u = true) (h2 : 2 ≤ stQ red q S u) :
    (S.filter q).length ≤ 2 + parQ red q S := by
  have hp := List.perm_cons_erase hu
  have hTn : (u :: S.erase u).Nodup := hp.nodup_iff.mp hSn
  have hEn : (S.erase u).Nodup := (List.nodup_cons.mp hTn).2
  have hE : S.erase u = S.filter (· != u) := hSn.erase_eq_filter u
  rw [parQ_perm hs q hSn hp, (hp.filter q).length_eq]
  -- rozkład po głowie u
  have hpar : parQ red q (u :: S.erase u) = stQ red q S u + parQ red q (S.erase u) := by
    unfold parQ stQ
    simp only [paryL, List.filter_append, List.length_append, List.filter_map, List.length_map]
    congr 1
    rw [hE, List.filter_filter]
    congr 1; apply List.filter_congr; intro y _
    simp only [Function.comp_def, hqu]
    cases (y != u) <;> cases q y <;> cases red u y <;> rfl
  obtain ⟨K, hKS, hK, hl⟩ := klika_zachlanna hs q (S.erase u) hEn
  have hK3 := klika_le3 hS4 hK (fun k hk => List.mem_of_mem_erase (hKS k hk).1)
  have hl' : ((S.erase u).filter q).length ≤ K.length + parQ red q (S.erase u) := by
    unfold parQ; simp only [Bool.and_assoc] at hl; exact hl
  rw [List.filter_cons_of_pos hqu, List.length_cons]
  omega

theorem suma_rowne {α : Type} (f g : α → Nat) : ∀ L : List α, (∀ x ∈ L, f x ≤ g x) →
    (L.map g).sum ≤ (L.map f).sum → ∀ x ∈ L, f x = g x
  | [], _, _ => fun _ h => by simp at h
  | a :: L, h, hs => by
    simp only [List.map_cons, List.sum_cons] at hs
    have h1 := h a (List.mem_cons_self ..)
    have h2 := suma_le f g L (fun x hx => h x (List.mem_cons_of_mem a hx))
    intro x hx
    rcases List.mem_cons.mp hx with rfl | hx
    · omega
    · exact suma_rowne f g L (fun x hx => h x (List.mem_cons_of_mem _ hx)) (by omega) x hx

theorem filtr_mono_n {p p' : Nat → Bool} : ∀ L : List Nat, (∀ x ∈ L, p x = true → p' x = true) →
    (L.filter p).length ≤ (L.filter p').length
  | [], _ => Nat.le_refl _
  | a :: L, h => by
    have ih := filtr_mono_n L (fun x hx => h x (List.mem_cons_of_mem a hx))
    by_cases hp : p a = true
    · have := h a (List.mem_cons_self ..) hp
      simp [List.filter_cons, hp, this]; omega
    · by_cases hp' : p' a = true <;> simp [List.filter_cons, hp, hp'] <;> omega

theorem paryL_albo {S : List Nat} {i j : Nat} (hi : i ∈ S) (hj : j ∈ S) (hij : i ≠ j) :
    (i, j) ∈ paryL S ∨ (j, i) ∈ paryL S := by
  induction S with
  | nil => simp at hi
  | cons x S ih =>
    simp only [paryL, List.mem_append, List.mem_map]
    rcases List.mem_cons.mp hi with rfl | hi' <;> rcases List.mem_cons.mp hj with rfl | hj'
    · exact absurd rfl hij
    · exact Or.inl (Or.inl ⟨j, hj', rfl⟩)
    · exact Or.inr (Or.inl ⟨i, hi', rfl⟩)
    · rcases ih hi' hj' with h | h
      · exact Or.inl (Or.inr h)
      · exact Or.inr (Or.inr h)

theorem rk_symm (red : Nat → Nat → Bool) (A : List Nat) (i j : Nat) : rk red A i j = rk red A j i := by
  unfold rk; congr 1; apply List.filter_congr; intro a _; exact Bool.and_comm _ _

theorem kolumna_rowna (d p : Nat) (h1 : 6 ≤ d) (h2 : d ≤ 8) (h3 : 7 ≤ p)
    (h : d * p + 64 = 8 * d + 8 * p + 2 * (if p == 7 then 1 else 0)) : (p = 7 → d = 6) ∧ (9 ≤ p → d = 8) := by
  have hd : d = 6 ∨ d = 7 ∨ d = 8 := by omega
  by_cases hp : p = 7
  · subst hp; rcases hd with rfl | rfl | rfl <;> simp at h ⊢
  · have e : (p == 7) = false := by simp [hp]
    rw [e] at h; simp at h
    rcases hd with rfl | rfl | rfl <;> omega

/-- **C1, 127 (analiza równości GPT)**: przy założeniach `c1_126` co najmniej 127 z 360 krawędzi A–S jest czerwonych -/
theorem c1_127 {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr5 : ¬ HasRed red V 5) (hb5 : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V)
    {S : List Nat} (hSn : S.Nodup) (hSB : ∀ y ∈ S, y ∈ Bl red V v) (hS4 : ¬ HasRed red S 4)
    (hA : (redNbhd red V v).length = 24) (hS15 : S.length = 15) :
    127 ≤ (S.map (fun i => pk red (redNbhd red V v) i)).sum := by
  apply Classical.byContradiction; intro hlt
  have hBP : ∀ e ∈ (paryL S).filter (fun e => !red e.1 e.2), e.1 ∈ S ∧ e.2 ∈ S ∧ e.1 ≠ e.2 ∧ red e.1 e.2 = false := by
    intro e he
    have h := List.mem_filter.mp he
    obtain ⟨h1, h2, h3⟩ := mem_paryL hSn h.1
    exact ⟨h1, h2, h3, by simpa using h.2⟩
  have hW := suma_par hs (fun i => pk red (redNbhd red V v) i) S hSn
  have hD : (S.map (fun i => dS red S i)).sum = 2 * ((paryL S).filter (fun e => !red e.1 e.2)).length := by
    have h := suma_par hs (fun _ => 1) S hSn
    simp only [Nat.mul_one] at h
    rw [suma_stala'] at h; omega
  -- pary
  have pL : ∀ e ∈ (paryL S).filter (fun e => !red e.1 e.2), 24 + rk red (redNbhd red V v) e.1 e.2 ≤
      (pk red (redNbhd red V v) e.1 + pk red (redNbhd red V v) e.2) + 8 := fun e he => by
    obtain ⟨h1, h2, h3, h4⟩ := hBP e he
    have := para_16 hs hV hr5 hb5 hv hSB h1 h2 h3 h4; omega
  have hL := suma_le _ _ _ pL
  have eL1 : (((paryL S).filter (fun e => !red e.1 e.2)).map (fun e => 24 + rk red (redNbhd red V v) e.1 e.2)).sum =
      ((paryL S).filter (fun e => !red e.1 e.2)).length * 24 +
      (((paryL S).filter (fun e => !red e.1 e.2)).map (fun e => rk red (redNbhd red V v) e.1 e.2)).sum := by
    rw [suma_dod, suma_stala']
  have eL2 : (((paryL S).filter (fun e => !red e.1 e.2)).map
      (fun e => (pk red (redNbhd red V v) e.1 + pk red (redNbhd red V v) e.2) + 8)).sum =
      (((paryL S).filter (fun e => !red e.1 e.2)).map (fun e => pk red (redNbhd red V v) e.1 + pk red (redNbhd red V v) e.2)).sum +
      ((paryL S).filter (fun e => !red e.1 e.2)).length * 8 := by
    rw [suma_dod, suma_stala']
  have hL2 : (((paryL S).filter (fun e => !red e.1 e.2)).map (fun e => rk red (redNbhd red V v) e.1 e.2)).sum =
      ((redNbhd red V v).map (fun a => parQ red (fun i => red a i) S)).sum := by
    unfold rk
    rw [suma_eq (fun e : Nat × Nat => (List.filter (fun a => red a e.1 && red a e.2) (redNbhd red V v)).length)
      (fun e : Nat × Nat => ((redNbhd red V v).map (fun a => if (red a e.1 && red a e.2) = true then 1 else 0)).sum) _
      (fun e _ => dl_ind _ _), ← suma_zamiana (fun a (e : Nat × Nat) => if (red a e.1 && red a e.2) = true then 1 else 0)]
    exact suma_eq _ _ _ (fun a _ => (dl_filtr_and _ _ _).symm)
  -- wiersze
  have pR : ∀ a ∈ redNbhd red V v, (S.filter (fun i => red a i)).length ≤ 3 + parQ red (fun i => red a i) S := fun a _ => by
    have := wiersz_3 hs hSn hS4 (fun i => red a i); simp only [Bool.and_assoc] at this; exact this
  have hR := suma_le _ _ _ pR
  have eR : ((redNbhd red V v).map (fun a => 3 + parQ red (fun i => red a i) S)).sum =
      (redNbhd red V v).length * 3 + ((redNbhd red V v).map (fun a => parQ red (fun i => red a i) S)).sum := by
    rw [suma_dod, suma_stala']
  have hP : (S.map (fun i => pk red (redNbhd red V v) i)).sum = ((redNbhd red V v).map (fun a => (S.filter (fun i => red a i)).length)).sum := by
    unfold pk
    rw [suma_eq _ (fun i => ((redNbhd red V v).map (fun a => if red a i then 1 else 0)).sum) _ (fun i _ => dl_ind _ _), ← suma_zamiana]
    exact suma_eq _ _ _ (fun a _ => (dl_ind _ _).symm)
  -- kolumny
  have pU : ∀ i ∈ S, dS red S i * pk red (redNbhd red V v) i + 64 ≤
      (8 * dS red S i + 8 * pk red (redNbhd red V v) i) + 2 * (if pk red (redNbhd red V v) i == 7 then 1 else 0) := fun i hi => by
    have h1 := stopien_S hs hb5 hv hSn hSB hS4 hi hS15
    have h2 := kolumna_7 hs hV hr5 hb5 hv hSB hi
    exact kolumna_arytm _ _ h1.1 h1.2 (by omega)
  have hU := suma_le _ _ _ pU
  have eU1 : (S.map (fun i => dS red S i * pk red (redNbhd red V v) i + 64)).sum =
      (S.map (fun i => dS red S i * pk red (redNbhd red V v) i)).sum + S.length * 64 := by rw [suma_dod, suma_stala']
  have eU2 : (S.map (fun i => (8 * dS red S i + 8 * pk red (redNbhd red V v) i) + 2 * (if pk red (redNbhd red V v) i == 7 then 1 else 0))).sum
      = 8 * (S.map (fun i => dS red S i)).sum + 8 * (S.map (fun i => pk red (redNbhd red V v) i)).sum
        + 2 * (S.map (fun i => if pk red (redNbhd red V v) i == 7 then 1 else 0)).sum := by
    rw [suma_dod, suma_dod, suma_mul_c, suma_mul_c, suma_mul_c]
  have hz : (S.map (fun i => if pk red (redNbhd red V v) i == 7 then 1 else 0)).sum ≤ 3 := by
    rw [← dl_ind]
    apply klika_le3 hS4 (K := S.filter (fun i => pk red (redNbhd red V v) i == 7))
    · refine ⟨hSn.sublist List.filter_sublist, fun a ha b hb hab => ?_⟩
      have ha' := List.mem_filter.mp ha; have hb' := List.mem_filter.mp hb
      cases hc : red a b
      · have := para_16 hs hV hr5 hb5 hv hSB ha'.1 hb'.1 hab hc
        simp at ha' hb'; omega
      · rfl
    · intro k hk; exact (List.mem_filter.mp hk).1
  -- równości
  have EL := suma_rowne _ _ _ pL (by omega)
  have ER := suma_rowne _ _ _ pR (by omega)
  have EU := suma_rowne _ _ _ pU (by omega)
  have hz3 : (S.map (fun i => if pk red (redNbhd red V v) i == 7 then 1 else 0)).sum = 3 := by omega
  have hP126 : (S.map (fun i => pk red (redNbhd red V v) i)).sum = 126 := by omega
  -- skojarzenia w wierszach
  have M : ∀ a ∈ redNbhd red V v, ∀ u ∈ S, red a u = true → stQ red (fun i => red a i) S u ≤ 1 := by
    intro a ha u hu hau
    apply Classical.byContradiction; intro h
    have := wiersz_2 hs hSn hS4 (fun i => red a i) hu hau (by omega)
    have := ER a ha; omega
  -- równość dla każdej niebieskiej pary
  have EP : ∀ i ∈ S, ∀ j ∈ S, i ≠ j → red i j = false →
      rk red (redNbhd red V v) i j + 16 = pk red (redNbhd red V v) i + pk red (redNbhd red V v) j := by
    intro i hi j hj hij hb
    rcases paryL_albo hi hj hij with h | h
    · have := EL (i, j) (List.mem_filter.mpr ⟨h, by simp [hb]⟩); simp at this; omega
    · have hb' : red j i = false := by rw [hs]; exact hb
      have := EL (j, i) (List.mem_filter.mpr ⟨h, by simp [hb']⟩); simp at this
      rw [rk_symm] at this; omega
  have KOL : ∀ i ∈ S, (pk red (redNbhd red V v) i = 7 → dS red S i = 6) ∧ (9 ≤ pk red (redNbhd red V v) i → dS red S i = 8) := by
    intro i hi
    have h1 := stopien_S hs hb5 hv hSn hSB hS4 hi hS15
    have h2 := kolumna_7 hs hV hr5 hb5 hv hSB hi
    exact kolumna_rowna _ _ h1.1 h1.2 (by omega) (EU i hi)
  have P7 : ∀ i ∈ S, 7 ≤ pk red (redNbhd red V v) i := fun i hi => by
    have := kolumna_7 hs hV hr5 hb5 hv hSB hi; omega
  -- żadna kolumna nie ma p ≥ 10
  have P9 : ∀ i ∈ S, pk red (redNbhd red V v) i ≤ 9 := by
    intro i hi
    apply Classical.byContradiction; intro hgt
    have hd8 := (KOL i hi).2 (by omega)
    obtain ⟨N, hNdef⟩ : ∃ N, N = S.filter (fun j => j != i && !red i j) := ⟨_, rfl⟩
    have hN : N.length = 8 := by rw [hNdef]; exact hd8
    have hNS : ∀ j ∈ N, j ∈ S ∧ j ≠ i ∧ red i j = false := fun j hj => by
      rw [hNdef] at hj
      have := List.mem_filter.mp hj; simp at this; exact ⟨this.1, this.2.1, this.2.2⟩
    -- (i) Σ_N r ≤ p
    have i1 : (N.map (fun j => rk red (redNbhd red V v) i j)).sum ≤ pk red (redNbhd red V v) i := by
      unfold rk
      rw [suma_eq _ (fun j => ((redNbhd red V v).map (fun a => if (red a i && red a j) = true then 1 else 0)).sum) _
        (fun j _ => dl_ind _ _), ← suma_zamiana (fun a j => if (red a i && red a j) = true then 1 else 0)]
      unfold pk; rw [dl_ind]
      apply suma_le; intro a ha
      by_cases hai : red a i = true
      · have e : (N.map (fun j => if (red a i && red a j) = true then 1 else 0)).sum = stQ red (fun i => red a i) S i := by
          rw [suma_eq _ (fun j => if red a j = true then 1 else 0) _ (fun j _ => by simp [hai]), ← dl_ind]
          unfold stQ; rw [hNdef, List.filter_filter]
          try (congr 1; apply List.filter_congr; intro j _; exact Bool.and_comm _ _)
        rw [e]; have := M a ha i hi hai; simp [hai]; omega
      · have e : (N.map (fun j => if (red a i && red a j) = true then 1 else 0)).sum = 0 := by
          rw [suma_eq _ (fun _ => 0) _ (fun j _ => by simp [hai]), suma_zero]
        rw [e]; exact Nat.zero_le _
    -- (ii) Σ_N (r + 16) = Σ_N (p_i + p_j)
    have i2 := suma_eq (fun j => rk red (redNbhd red V v) i j + 16)
      (fun j => pk red (redNbhd red V v) i + pk red (redNbhd red V v) j) N
      (fun j hj => by obtain ⟨h1, h2, h3⟩ := hNS j hj; exact EP i hi j h1 (Ne.symm h2) h3)
    rw [suma_dod, suma_dod, suma_stala', suma_stala', hN] at i2
    -- (iii) Σ_N p_j + Σ_N [p_j = 7] ≥ 64
    have i3 := suma_le (fun _ => 8) (fun j => pk red (redNbhd red V v) j + (if pk red (redNbhd red V v) j == 7 then 1 else 0)) N
      (fun j hj => by
        have := P7 j (hNS j hj).1
        by_cases h7 : pk red (redNbhd red V v) j = 7 <;> simp [h7] <;> omega)
    rw [suma_stala', suma_dod, hN] at i3
    -- (iv) Σ_N [p_j = 7] ≤ 3
    have i4 : (N.map (fun j => if pk red (redNbhd red V v) j == 7 then 1 else 0)).sum ≤ 3 := by
      rw [← dl_ind, hNdef, List.filter_filter]
      have := filtr_mono_n (p := fun j => pk red (redNbhd red V v) j == 7 && (j != i && !red i j))
        (p' := fun j => pk red (redNbhd red V v) j == 7) S (fun j _ h => by simp at h ⊢; exact h.1)
      have hz' : (S.filter (fun j => pk red (redNbhd red V v) j == 7)).length = 3 := by rw [dl_ind]; exact hz3
      omega
    have t1 : (N.map (rk red (redNbhd red V v) i)).sum = (N.map (fun j => rk red (redNbhd red V v) i j)).sum := rfl
    have t2 : (N.map (pk red (redNbhd red V v))).sum = (N.map (fun j => pk red (redNbhd red V v) j)).sum := rfl
    omega
  -- kolumny z p = 7 są izolowane w swoich wierszach
  have ISO7 : ∀ i ∈ S, pk red (redNbhd red V v) i = 7 → ∀ a ∈ redNbhd red V v, red a i = true →
      stQ red (fun i => red a i) S i = 0 := by
    intro i hi h7 a ha hai
    apply Classical.byContradiction; intro hne
    obtain ⟨j, hj⟩ := List.exists_mem_of_length_pos (Nat.pos_of_ne_zero hne)
    have hj' := List.mem_filter.mp hj
    simp at hj'
    obtain ⟨hjS, haj, hji, hij⟩ := hj'
    have e := EP i hi j hjS (Ne.symm hji) hij
    have := P9 j hjS
    have hpos : 0 < rk red (redNbhd red V v) i j :=
      List.length_pos_of_mem (List.mem_filter.mpr ⟨ha, by simp [hai, haj]⟩)
    omega
  -- izolowane wystąpienia: iso_a = 6 − |R_a|
  have ISO : ∀ a ∈ redNbhd red V v,
      (S.filter (fun u => red a u && stQ red (fun i => red a i) S u == 0)).length + (S.filter (fun i => red a i)).length = 6 := by
    intro a ha
    have h2 := parQ_stopnie hs (fun i => red a i) hSn
    have hd : ((S.filter (fun i => red a i)).map (fun u => dS red (S.filter (fun i => red a i)) u)).sum =
        ((S.filter (fun i => red a i)).map (fun u => stQ red (fun i => red a i) S u)).sum := by
      apply suma_eq; intro u _
      unfold dS stQ; rw [List.filter_filter]
      try (congr 1; apply List.filter_congr; intro j _; exact Bool.and_comm _ _)
    have A1 : 2 * parQ red (fun i => red a i) S = ((S.filter (fun i => red a i)).map (fun u => stQ red (fun i => red a i) S u)).sum := by
      rw [← hd]; exact h2
    have h1 := suma_eq (fun u => stQ red (fun i => red a i) S u + (if stQ red (fun i => red a i) S u == 0 then 1 else 0))
      (fun _ => 1) (S.filter (fun i => red a i))
      (fun u hu => by
        have hu' := List.mem_filter.mp hu
        have := M a ha u hu'.1 hu'.2
        by_cases h0 : stQ red (fun i => red a i) S u = 0 <;> simp [h0] <;> omega)
    rw [suma_dod, suma_stala', ← dl_ind, List.filter_filter] at h1
    have e : (S.filter (fun u => (stQ red (fun i => red a i) S u == 0) && red a u)).length =
        (S.filter (fun u => red a u && stQ red (fun i => red a i) S u == 0)).length := by
      congr 1; apply List.filter_congr; intro u _; exact Bool.and_comm _ _
    have A2 : ((S.filter (fun i => red a i)).map (fun u => stQ red (fun i => red a i) S u)).sum +
        (S.filter (fun u => red a u && stQ red (fun i => red a i) S u == 0)).length = (S.filter (fun i => red a i)).length := by
      rw [← e]; have := h1; simp only [Nat.mul_one] at this; exact this
    have A3 : (S.filter (fun i => red a i)).length = 3 + parQ red (fun i => red a i) S := ER a ha
    omega
  have sISO := suma_eq (fun a => (S.filter (fun u => red a u && stQ red (fun i => red a i) S u == 0)).length +
    (S.filter (fun i => red a i)).length) (fun _ => 6) (redNbhd red V v) ISO
  rw [suma_dod, suma_stala', hA, ← hP, hP126] at sISO
  -- co najmniej 21 izolowanych wystąpień (trzy kolumny z p = 7)
  have low := suma_le (fun a => (S.filter (fun i => pk red (redNbhd red V v) i == 7 && red a i)).length)
    (fun a => (S.filter (fun u => red a u && stQ red (fun i => red a i) S u == 0)).length) (redNbhd red V v)
    (fun a ha => filtr_mono_n S (fun i hi h => by
      simp at h
      have := ISO7 i hi h.1 a ha h.2
      simp [h.2, this]))
  have cnt : ((redNbhd red V v).map (fun a => (S.filter (fun i => pk red (redNbhd red V v) i == 7 && red a i)).length)).sum = 21 := by
    rw [suma_eq _ (fun a => (S.map (fun i => if (pk red (redNbhd red V v) i == 7 && red a i) = true then 1 else 0)).sum) _
      (fun a _ => dl_ind _ _), suma_zamiana]
    rw [suma_eq _ (fun i => 7 * (if pk red (redNbhd red V v) i == 7 then 1 else 0)) _ (fun i _ => by
      by_cases h7 : pk red (redNbhd red V v) i = 7
      · have e : (pk red (redNbhd red V v) i == 7) = true := by simp [h7]
        simp only [e, Bool.true_and]
        rw [← dl_ind]; unfold pk at h7; rw [h7]; rfl
      · have e : (pk red (redNbhd red V v) i == 7) = false := by simp [h7]
        simp only [e, Bool.false_and, Bool.false_eq_true, ite_false]; rw [suma_zero])]
    rw [suma_mul_c, hz3]
  omega

end RamseyCore
