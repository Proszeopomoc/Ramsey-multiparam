import RamseyCore.Odleglosc4

/-!
  Hipotetyczne (5,5)-dobre kolorowanie K43: co najmniej 114 krawędzi leży w ≥ 10 jednobarwnych trójkątach swojego koloru
  (Claude, 30.12.2026), Lean 4 core. Pomysł rachunku: GPT „Astra 6.3”; zapis, wzmocnienie przez podzielność i dowód: Claude.

  x(a,b) = liczba c, dla których trójkąt abc jest jednobarwny (`Xe`) = rozmiar wspólnego sąsiedztwa w kolorze ab.
  * `Xe_le13`: x(a,b) ≤ 13, bo wspólne sąsiedztwo w kolorze ab jest grafem (3,5) (R(3,5) = 14, `R35_le_14`).
  * `T3_distinct43`: uporządkowanych trójek różnych wierzchołków jest 43·42·41 = 74046.
  * Goodman (`trojki43`, przy R(4,5) ≤ 25): niejednobarwnych trójek ≤ 3·43·441, więc Σ x ≥ 17157; Σ x jest parzysta
    (`sym_even`) i podzielna przez 3 (Goodman), więc Σ x ≥ 17160.
  * Σ x ≤ 9·1806 + 4·K, gdzie K = liczba par uporządkowanych z x ≥ 10; stąd K ≥ 227, a K jest parzyste, więc ≥ 228,
    czyli ≥ 114 krawędzi (`krawedzie114`).
  Kalibracja (poza Lean): znane grafy (5,5,42) mają średnio 329 takich krawędzi, więc to ograniczenie jest daleko od sprzeczności.
-/

namespace RamseyCore

def monoB (red : Nat → Nat → Bool) (a b c : Nat) : Bool :=
  distinct3 a b c && (red a b == red a c) && (red a b == red b c)

def Xe (red : Nat → Nat → Bool) (n a b : Nat) : Int := sumTo n (fun c => if monoB red a b c then 1 else 0)

theorem sumTo_zero (n : Nat) : sumTo n (fun _ => (0 : Int)) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [sumTo, ih]

theorem sumTo_one (n : Nat) : sumTo n (fun _ => (1 : Int)) = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [sumTo, ih]; omega

theorem sumTo_le (n : Nat) (f g : Nat → Int) (h : ∀ i, i < n → f i ≤ g i) : sumTo n f ≤ sumTo n g := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih =>
    simp only [sumTo]
    have h1 := ih (fun i hi => h i (by omega))
    have h2 := h n (by omega)
    omega

theorem lin2 (n : Nat) (f g : Nat → Int) (α β : Int) :
    sumTo n (fun i => α * f i + β * g i) = α * sumTo n f + β * sumTo n g := by
  rw [sumTo_add, sumTo_smul, sumTo_smul]

theorem len_dwa (n a b : Nat) (ha : a < n) (hb : b < n) (hab : a ≠ b) :
    ((List.range n).filter (fun c => c != a && c != b)).length + 2 = n := by
  have h1 := len_others (List.range n) (List.nodup_range ..) a (List.mem_range.mpr ha)
  have hnd := nodup_filter (fun x => x != a) (List.range n) (List.nodup_range ..)
  have hbm : b ∈ (List.range n).filter (fun x => x != a) :=
    List.mem_filter.mpr ⟨List.mem_range.mpr hb, bne_iff_ne.mpr (fun e => hab e.symm)⟩
  have h2 := len_others _ hnd b hbm
  have e : ((List.range n).filter (fun x => x != a)).filter (fun x => x != b)
      = (List.range n).filter (fun c => c != a && c != b) := by
    rw [List.filter_filter]
    apply List.filter_congr
    intro x _
    cases (x != a) <;> cases (x != b) <;> rfl
  rw [List.length_range] at h1
  rw [e] at h2
  omega

theorem wiersz1 (n a : Nat) (ha : a < n) : sumTo n (fun b => if (b != a) then (1 : Int) else 0) = (n : Int) - 1 := by
  have h := suma_wskaznikow n (fun b => b != a)
  try dsimp only at h
  rw [h]
  have := len_others (List.range n) (List.nodup_range ..) a (List.mem_range.mpr ha)
  rw [List.length_range] at this
  omega

theorem wewn (n a b : Nat) (ha : a < n) (hb : b < n) (hab : a ≠ b) :
    sumTo n (fun c => if distinct3 a b c then (1 : Int) else 0) = (n : Int) - 2 := by
  have e : ∀ c, distinct3 a b c = (c != a && c != b) := by
    intro c; unfold distinct3
    rw [bne_iff_ne.mpr hab, Bool.true_and, bne_symm a c, bne_symm b c]
  have h := suma_wskaznikow n (fun c => c != a && c != b)
  try dsimp only at h
  rw [show (fun c => if distinct3 a b c then (1 : Int) else 0) = (fun c => if (c != a && c != b) then 1 else 0)
    from funext (fun c => by rw [e c]), h]
  have := len_dwa n a b ha hb hab
  omega

theorem distinct3_aa (a c : Nat) : distinct3 a a c = false := by
  unfold distinct3; simp

theorem T3_distinct43 : T3 43 (fun a b c => if distinct3 a b c then (1 : Int) else 0) = 74046 := by
  have row : ∀ a, a < 43 → sumTo 43 (fun b => sumTo 43 (fun c => if distinct3 a b c then (1 : Int) else 0)) = 1722 := by
    intro a ha
    have e : sumTo 43 (fun b => sumTo 43 (fun c => if distinct3 a b c then (1 : Int) else 0))
        = sumTo 43 (fun b => 41 * (if (b != a) then (1 : Int) else 0)) := by
      apply sumTo_ext
      intro b hb
      by_cases hab : a = b
      · subst hab
        rw [show (fun c => if distinct3 a a c then (1 : Int) else 0) = (fun _ => 0)
          from funext (fun c => by rw [distinct3_aa]; rfl), sumTo_zero]
        simp
      · rw [wewn 43 a b ha hb hab, bne_iff_ne.mpr (fun h => hab h.symm)]
        simp
    rw [e, sumTo_smul, wiersz1 43 a ha]
    omega
  unfold T3
  rw [sumTo_ext 43 (fun a => sumTo 43 (fun b => sumTo 43 (fun c => if distinct3 a b c then (1 : Int) else 0)))
    (fun _ => 1722 * 1) (fun a ha => by (try dsimp only); have := row a ha; omega), sumTo_smul, sumTo_one]
  omega

theorem rozklad_trojek (red : Nat → Nat → Bool) (a b c : Nat) :
    (if distinct3 a b c then (1 : Int) else 0) = (if monoB red a b c then 1 else 0) + M red a b c := by
  unfold monoB M
  generalize distinct3 a b c = d
  generalize (red a b == red a c) = q1
  generalize (red a b == red b c) = q2
  cases d <;> cases q1 <;> cases q2 <;> rfl

theorem monoB_symm (red : Nat → Nat → Bool) (hs : Symm red) (a b c : Nat) : monoB red a b c = monoB red b a c := by
  unfold monoB distinct3
  rw [hs b a, bne_symm b a]
  generalize (a != b) = p1
  generalize (a != c) = p2
  generalize (b != c) = p3
  generalize (red a b == red a c) = q1
  generalize (red a b == red b c) = q2
  cases p1 <;> cases p2 <;> cases p3 <;> cases q1 <;> cases q2 <;> rfl

theorem Xe_symm (red : Nat → Nat → Bool) (hs : Symm red) (n a b : Nat) : Xe red n a b = Xe red n b a := by
  unfold Xe
  apply sumTo_ext
  intro c _
  rw [monoB_symm red hs a b c]

theorem Xe_diag (red : Nat → Nat → Bool) (n a : Nat) : Xe red n a a = 0 := by
  unfold Xe
  rw [show (fun c => if monoB red a a c then (1 : Int) else 0) = (fun _ => 0)
    from funext (fun c => by simp [monoB, distinct3_aa])]
  exact sumTo_zero n

theorem klika_red2 (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (a b : Nat) (ha : a ∈ V) (hb : b ∈ V)
    (hab : a ≠ b) (hr : red a b = true) (K : List Nat) (hK : RedClique red K)
    (hsub : ∀ x ∈ K, x ∈ V ∧ x ≠ a ∧ x ≠ b ∧ red a x = true ∧ red b x = true) :
    HasRed red V (K.length + 2) := by
  refine ⟨a :: b :: K, ?_, by simp, ?_, ?_⟩
  · intro x hx
    simp only [List.mem_cons] at hx
    rcases hx with h | h | h
    · rw [h]; exact ha
    · rw [h]; exact hb
    · exact (hsub x h).1
  · refine List.nodup_cons.mpr ⟨?_, List.nodup_cons.mpr ⟨?_, hK.1⟩⟩
    · intro h
      simp only [List.mem_cons] at h
      rcases h with h | h
      · exact hab h
      · exact (hsub a h).2.1 rfl
    · intro h; exact (hsub b h).2.2.1 rfl
  · intro x hx y hy hxy
    simp only [List.mem_cons] at hx hy
    have hba : red b a = true := by rw [hs]; exact hr
    rcases hx with rfl | rfl | hx <;> rcases hy with rfl | rfl | hy
    · exact absurd rfl hxy
    · exact hr
    · exact (hsub y hy).2.2.2.1
    · exact hba
    · exact absurd rfl hxy
    · exact (hsub y hy).2.2.2.2
    · rw [hs]; exact (hsub x hx).2.2.2.1
    · rw [hs]; exact (hsub x hx).2.2.2.2
    · exact hK.2 x hx y hy hxy

theorem klika_blue2 (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (a b : Nat) (ha : a ∈ V) (hb : b ∈ V)
    (hab : a ≠ b) (hr : red a b = false) (K : List Nat) (hK : BlueClique red K)
    (hsub : ∀ x ∈ K, x ∈ V ∧ x ≠ a ∧ x ≠ b ∧ red a x = false ∧ red b x = false) :
    HasBlue red V (K.length + 2) := by
  refine ⟨a :: b :: K, ?_, by simp, ?_, ?_⟩
  · intro x hx
    simp only [List.mem_cons] at hx
    rcases hx with h | h | h
    · rw [h]; exact ha
    · rw [h]; exact hb
    · exact (hsub x h).1
  · refine List.nodup_cons.mpr ⟨?_, List.nodup_cons.mpr ⟨?_, hK.1⟩⟩
    · intro h
      simp only [List.mem_cons] at h
      rcases h with h | h
      · exact hab h
      · exact (hsub a h).2.1 rfl
    · intro h; exact (hsub b h).2.2.1 rfl
  · intro x hx y hy hxy
    simp only [List.mem_cons] at hx hy
    have hba : red b a = false := by rw [hs]; exact hr
    rcases hx with rfl | rfl | hx <;> rcases hy with rfl | rfl | hy
    · exact absurd rfl hxy
    · exact hr
    · exact (hsub y hy).2.2.2.1
    · exact hba
    · exact absurd rfl hxy
    · exact (hsub y hy).2.2.2.2
    · rw [hs]; exact (hsub x hx).2.2.2.1
    · rw [hs]; exact (hsub x hx).2.2.2.2
    · exact hK.2 x hx y hy hxy

/-- wspólne sąsiedztwo w kolorze krawędzi ab jest grafem (3,5): x(a,b) ≤ 13 -/
theorem Xe_le13 (red : Nat → Nat → Bool) (hs : Symm red)
    (hr : ¬ HasRed red (List.range 43) 5) (hb : ¬ HasBlue red (List.range 43) 5)
    (a b : Nat) (ha : a < 43) (hb' : b < 43) (hab : a ≠ b) : Xe red 43 a b ≤ 13 := by
  have h := suma_wskaznikow 43 (fun c => monoB red a b c)
  try dsimp only at h
  unfold Xe
  rw [h]
  apply Classical.byContradiction
  intro hlt
  have hlen : 14 ≤ ((List.range 43).filter (fun c => monoB red a b c)).length := by omega
  have hWnd := nodup_filter (fun c => monoB red a b c) (List.range 43) (List.nodup_range ..)
  have hmemW : ∀ x ∈ (List.range 43).filter (fun c => monoB red a b c),
      x ∈ List.range 43 ∧ x ≠ a ∧ x ≠ b ∧ red a x = red a b ∧ red b x = red a b := by
    intro x hx
    rw [List.mem_filter] at hx
    obtain ⟨hx1, hx2⟩ := hx
    unfold monoB distinct3 at hx2
    simp only [Bool.and_eq_true, bne_iff_ne, beq_iff_eq] at hx2
    obtain ⟨⟨⟨⟨_, h2⟩, h3⟩, h4⟩, h5⟩ := hx2
    exact ⟨hx1, fun e => h2 e.symm, fun e => h3 e.symm, h4.symm, h5.symm⟩
  have haV : a ∈ List.range 43 := List.mem_range.mpr ha
  have hbV : b ∈ List.range 43 := List.mem_range.mpr hb'
  cases hc : red a b
  · rcases (ramsey_symm 3 5 14 R35_le_14) red hs _ hWnd hlen with ⟨K, hKW, hKl, hKc⟩ | ⟨K, hKW, hKl, hKc⟩
    · exact hr ⟨K, fun x hx => (hmemW x (hKW x hx)).1, hKl, hKc⟩
    · have := klika_blue2 red hs (List.range 43) a b haV hbV hab hc K hKc (fun x hx => by
        obtain ⟨h1, h2, h3, h4, h5⟩ := hmemW x (hKW x hx)
        exact ⟨h1, h2, h3, h4.trans hc, h5.trans hc⟩)
      rw [hKl] at this
      exact hb this
  · rcases R35_le_14 red hs _ hWnd hlen with ⟨K, hKW, hKl, hKc⟩ | ⟨K, hKW, hKl, hKc⟩
    · have := klika_red2 red hs (List.range 43) a b haV hbV hab hc K hKc (fun x hx => by
        obtain ⟨h1, h2, h3, h4, h5⟩ := hmemW x (hKW x hx)
        exact ⟨h1, h2, h3, h4.trans hc, h5.trans hc⟩)
      rw [hKl] at this
      exact hr this
    · exact hb ⟨K, fun x hx => (hmemW x (hKW x hx)).1, hKl, hKc⟩

/-- **co najmniej 114 krawędzi z x ≥ 10**: liczba par uporządkowanych (a,b), a ≠ b, z x(a,b) ≥ 10 wynosi 2j, j ≥ 114 -/
theorem krawedzie114 (h45 : Ramsey 4 5 25) (red : Nat → Nat → Bool) (hs : Symm red)
    (hr : ¬ HasRed red (List.range 43) 5) (hb : ¬ HasBlue red (List.range 43) 5) :
    ∃ j, sumTo 43 (fun a => sumTo 43 (fun b => if (a != b && decide (10 ≤ Xe red 43 a b)) then (1 : Int) else 0))
      = 2 * j ∧ 114 ≤ j := by
  have hT := trojki43 h45 red hs hr hb
  have hg := goodman 43 red hs
  have hD := T3_distinct43
  have hsplit : T3 43 (fun a b c => if distinct3 a b c then (1 : Int) else 0)
      = T3 43 (fun a b c => if monoB red a b c then (1 : Int) else 0) + T3 43 (M red) := by
    calc T3 43 (fun a b c => if distinct3 a b c then (1 : Int) else 0)
        = T3 43 (fun a b c => (fun a b c => if monoB red a b c then (1 : Int) else 0) a b c + M red a b c) :=
          congrArg (T3 43) (funext fun a => funext fun b => funext fun c => rozklad_trojek red a b c)
      _ = _ := T3_add 43 _ (M red)
  have hSX : sumTo 43 (fun a => sumTo 43 (fun b => Xe red 43 a b))
      = T3 43 (fun a b c => if monoB red a b c then (1 : Int) else 0) := rfl
  obtain ⟨k, hk⟩ := sym_even 43 (fun a b => Xe red 43 a b) (fun a b => Xe_symm red hs 43 a b) (fun a => Xe_diag red 43 a)
  -- górne ograniczenie Σ x ≤ 9·Σ[a≠b] + 4·K
  have hup : sumTo 43 (fun a => sumTo 43 (fun b => Xe red 43 a b))
      ≤ sumTo 43 (fun a => 9 * sumTo 43 (fun b => if (b != a) then (1 : Int) else 0)
          + 4 * sumTo 43 (fun b => if (a != b && decide (10 ≤ Xe red 43 a b)) then (1 : Int) else 0)) := by
    apply sumTo_le
    intro a ha
    try dsimp only
    rw [← lin2]
    apply sumTo_le
    intro b hb'
    try dsimp only
    by_cases hab : a = b
    · subst hab
      rw [Xe_diag]
      simp
    · have h13 := Xe_le13 red hs hr hb a b ha hb' hab
      have hne : (a != b) = true := bne_iff_ne.mpr hab
      have hne' : (b != a) = true := bne_iff_ne.mpr (fun e => hab e.symm)
      rw [hne, hne']
      by_cases h10 : 10 ≤ Xe red 43 a b
      · simp [h10] <;> omega
      · simp [h10] <;> omega
  have hrow : ∀ a, a < 43 → sumTo 43 (fun b => if (b != a) then (1 : Int) else 0) = 42 := by
    intro a ha; rw [wiersz1 43 a ha]; omega
  have hsplit2 : sumTo 43 (fun a => 9 * sumTo 43 (fun b => if (b != a) then (1 : Int) else 0)
          + 4 * sumTo 43 (fun b => if (a != b && decide (10 ≤ Xe red 43 a b)) then (1 : Int) else 0))
      = 9 * (43 * 42) + 4 * sumTo 43 (fun a => sumTo 43 (fun b =>
          if (a != b && decide (10 ≤ Xe red 43 a b)) then (1 : Int) else 0)) := by
    rw [lin2, sumTo_ext 43 (fun a => sumTo 43 (fun b => if (b != a) then (1 : Int) else 0)) (fun _ => 42 * 1)
      (fun a ha => by (try dsimp only); have := hrow a ha; omega), sumTo_smul, sumTo_one]
    omega
  -- parzystość K
  obtain ⟨j, hj⟩ := sym_even 43 (fun a b => if (a != b && decide (10 ≤ Xe red 43 a b)) then (1 : Int) else 0)
    (fun a b => by (try dsimp only); rw [bne_symm a b, Xe_symm red hs 43 a b])
    (fun a => by simp)
  try dsimp only at hk hj
  refine ⟨j, hj, ?_⟩
  rw [hsplit2] at hup
  rw [hj] at hup
  omega

end RamseyCore
