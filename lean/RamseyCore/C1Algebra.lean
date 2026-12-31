import RamseyCore.Pokrycie2

/-!
  Algebra połączeń A × S dla hipotezy C1 (wyprowadzenie GPT na podstawie praw z preprintu, 31.12.2026;
  sprawdzone i sformalizowane przez Claude, z przejściem od grafu do nierówności). Lean 4 core.

  Dobre kolorowanie, v, A = czerwone sąsiedztwo v (|A| = 24), S ⊆ B (niebieskie sąsiedztwo), |S| = 15, bez czerwonej K4.
  p i = liczba czerwonych krawędzi z kolumny i ∈ S do A, P = Σ p i (czerwone krawędzie między A i S).
  * `kolumna_7`: p i ≥ 7 (z R(4,4) = 18); `stopien_S`: niebieski stopień w S jest między 6 a 8 (z R(3,4) = 9);
  * `para_16`: dla niebieskiej pary i j w S: p i + p j ≥ 16 + r i j (z R(4,3) = 9);
  * `wiersz_3`: dla każdego a: |R a| ≤ 3 + e_B(R a) (pokrycie wierzchołkowe; czerwona klika w S ma ≤ 3 elementy);
  * `c1_126`: **P ≥ 126** — co najmniej 126 z 360 krawędzi między A i S jest czerwonych.
-/

namespace RamseyCore

def ind (b : Bool) : Nat := if b then 1 else 0

theorem suma_dod {α : Type} (f g : α → Nat) : ∀ L : List α, (L.map (fun x => f x + g x)).sum = (L.map f).sum + (L.map g).sum
  | [] => rfl
  | a :: L => by simp only [List.map_cons, List.sum_cons, suma_dod f g L]; omega

theorem suma_le {α : Type} (f g : α → Nat) : ∀ L : List α, (∀ x ∈ L, f x ≤ g x) → (L.map f).sum ≤ (L.map g).sum
  | [], _ => Nat.le_refl _
  | a :: L, h => by
    simp only [List.map_cons, List.sum_cons]
    have := suma_le f g L (fun x hx => h x (List.mem_cons_of_mem a hx))
    have := h a (List.mem_cons_self ..); omega

theorem suma_zero {α : Type} : ∀ L : List α, (L.map (fun _ => (0 : Nat))).sum = 0
  | [] => rfl
  | _ :: L => by simp [suma_zero L]

theorem suma_zamiana {α β : Type} (f : α → β → Nat) : ∀ (L1 : List α) (L2 : List β),
    (L1.map (fun a => (L2.map (f a)).sum)).sum = (L2.map (fun b => (L1.map (fun a => f a b)).sum)).sum
  | [], L2 => by simp [suma_zero]
  | a :: L1, L2 => by
    simp only [List.map_cons, List.sum_cons]
    rw [suma_zamiana f L1 L2, ← suma_dod]

theorem suma_stala' {α : Type} (c : Nat) : ∀ L : List α, (L.map (fun _ => c)).sum = L.length * c
  | [] => by simp
  | _ :: L => by simp [suma_stala' c L, Nat.succ_mul]; omega

/-- pary (x, y) z x przed y w liście -/
def paryL : List Nat → List (Nat × Nat)
  | [] => []
  | x :: L => L.map (fun y => (x, y)) ++ paryL L

/-- **wiersz**: w liście S bez czerwonej K4 (i bez powtórzeń) liczba elementów spełniających q jest co najwyżej
    3 + liczba niebieskich par wśród nich (zachłannie budowana czerwona klika ma ≤ 3 elementy) -/
theorem klika_zachlanna {red : Nat → Nat → Bool} (hs : Symm red) (q : Nat → Bool) : ∀ S : List Nat, S.Nodup →
    ∃ K : List Nat, (∀ k ∈ K, k ∈ S ∧ q k = true) ∧ RedClique red K ∧
      (S.filter q).length ≤ K.length + ((paryL S).filter (fun e => !red e.1 e.2 && q e.1 && q e.2)).length
  | [], _ => ⟨[], fun _ h => by simp at h, ⟨List.nodup_nil, fun _ h => by simp at h⟩, by simp [paryL]⟩
  | x :: S, hn => by
    have hxS : x ∉ S := (List.nodup_cons.mp hn).1
    obtain ⟨K, hKS, hK, hl⟩ := klika_zachlanna hs q S (List.nodup_cons.mp hn).2
    have hpar : ((paryL (x :: S)).filter (fun e => !red e.1 e.2 && q e.1 && q e.2)).length =
        (S.filter (fun y => !red x y && q x && q y)).length +
        ((paryL S).filter (fun e => !red e.1 e.2 && q e.1 && q e.2)).length := by
      simp only [paryL, List.filter_append, List.length_append, List.filter_map, List.length_map]
      rfl
    by_cases hq : q x = true
    · by_cases hall : ∀ k ∈ K, red x k = true
      · refine ⟨x :: K, fun k hk => ?_, ⟨List.nodup_cons.mpr ⟨fun h => hxS (hKS x h).1, hK.1⟩, fun a ha b hb hab => ?_⟩, ?_⟩
        · rcases List.mem_cons.mp hk with rfl | hk
          · exact ⟨List.mem_cons_self .., hq⟩
          · exact ⟨List.mem_cons_of_mem _ (hKS k hk).1, (hKS k hk).2⟩
        · simp only [List.mem_cons] at ha hb
          rcases ha with rfl | ha <;> rcases hb with rfl | hb
          · exact absurd rfl hab
          · exact hall b hb
          · rw [hs]; exact hall a ha
          · exact hK.2 a ha b hb hab
        · rw [hpar, List.filter_cons_of_pos hq]; simp only [List.length_cons]; omega
      · obtain ⟨k, hkK, hk⟩ : ∃ k ∈ K, red x k = false := by
          apply Classical.byContradiction; intro hne
          exact hall (fun k hk => by cases h : red x k; exact absurd ⟨k, hk, h⟩ hne; rfl)
        obtain ⟨hkS, hqk⟩ := hKS k hkK
        have h1 : 0 < (S.filter (fun y => !red x y && q x && q y)).length := by
          apply List.length_pos_of_mem
          exact List.mem_filter.mpr ⟨hkS, by simp [hk, hq, hqk]⟩
        refine ⟨K, fun k hk => ⟨List.mem_cons_of_mem _ (hKS k hk).1, (hKS k hk).2⟩, hK, ?_⟩
        rw [hpar, List.filter_cons_of_pos hq]; simp only [List.length_cons]; omega
    · refine ⟨K, fun k hk => ⟨List.mem_cons_of_mem _ (hKS k hk).1, (hKS k hk).2⟩, hK, ?_⟩
      rw [hpar]; simp only [List.filter_cons, hq]; simp; omega

theorem suma_eq {α : Type} (f g : α → Nat) : ∀ L : List α, (∀ x ∈ L, f x = g x) → (L.map f).sum = (L.map g).sum
  | [], _ => rfl
  | a :: L, h => by
    simp only [List.map_cons, List.sum_cons, h a (List.mem_cons_self ..),
      suma_eq f g L (fun x hx => h x (List.mem_cons_of_mem a hx))]

theorem suma_filtr {α : Type} (p : α → Bool) (f : α → Nat) : ∀ L : List α,
    ((L.filter p).map f).sum = (L.map (fun y => if p y then f y else 0)).sum
  | [] => rfl
  | a :: L => by
    by_cases h : p a = true
    · simp [List.filter_cons, h, suma_filtr p f L]
    · simp [List.filter_cons, h, suma_filtr p f L]

theorem suma_ind_mul {α : Type} (p : α → Bool) (c : Nat) : ∀ L : List α,
    (L.map (fun y => if p y then 1 else 0)).sum * c = (L.map (fun y => if p y then c else 0)).sum
  | [] => by simp
  | a :: L => by
    simp only [List.map_cons, List.sum_cons, Nat.add_mul, suma_ind_mul p c L]
    by_cases h : p a = true <;> simp [h]

theorem mem_paryL {S : List Nat} (hS : S.Nodup) {e : Nat × Nat} (h : e ∈ paryL S) :
    e.1 ∈ S ∧ e.2 ∈ S ∧ e.1 ≠ e.2 := by
  induction S with
  | nil => simp [paryL] at h
  | cons x S ih =>
    simp only [paryL, List.mem_append, List.mem_map] at h
    have hx := (List.nodup_cons.mp hS)
    rcases h with ⟨y, hy, rfl⟩ | h
    · exact ⟨List.mem_cons_self .., List.mem_cons_of_mem _ hy, fun e => hx.1 (by have h' : x = y := e; rw [h']; exact hy)⟩
    · obtain ⟨h1, h2, h3⟩ := ih hx.2 h
      exact ⟨List.mem_cons_of_mem _ h1, List.mem_cons_of_mem _ h2, h3⟩

/-- czerwona klika w S bez czerwonej K4 ma ≤ 3 elementy -/
theorem klika_le3 {red : Nat → Nat → Bool} {S K : List Nat} (hS4 : ¬ HasRed red S 4) (hK : RedClique red K)
    (hKS : ∀ k ∈ K, k ∈ S) : K.length ≤ 3 := by
  apply Classical.byContradiction; intro h
  apply hS4
  refine ⟨K.take 4, fun y hy => hKS y (List.mem_of_mem_take hy), by simp; omega,
    hK.1.sublist (List.take_sublist 4 K), fun a ha b hb hab => hK.2 a (List.mem_of_mem_take ha) b (List.mem_of_mem_take hb) hab⟩

/-- **wiersz**: |R a| ≤ 3 + e_B(R a) -/
theorem wiersz_3 {red : Nat → Nat → Bool} (hs : Symm red) {S : List Nat} (hSn : S.Nodup) (hS4 : ¬ HasRed red S 4)
    (q : Nat → Bool) :
    (S.filter q).length ≤ 3 + ((paryL S).filter (fun e => !red e.1 e.2 && q e.1 && q e.2)).length := by
  obtain ⟨K, hKS, hK, hl⟩ := klika_zachlanna hs q S hSn
  have := klika_le3 hS4 hK (fun k hk => (hKS k hk).1); omega

/-- niebieski stopień w liście: niebiescy sąsiedzi i wśród S (bez i) -/
def dS (red : Nat → Nat → Bool) (S : List Nat) (i : Nat) : Nat := (S.filter (fun j => j != i && !red i j)).length

theorem dl_ind {α : Type} (p : α → Bool) : ∀ L : List α, (L.filter p).length = (L.map (fun y => if p y then 1 else 0)).sum
  | [] => rfl
  | a :: L => by
    by_cases h : p a = true
    · simp [List.filter_cons, h, dl_ind p L]; omega
    · simp [List.filter_cons, h, dl_ind p L]

/-- **podwójne zliczanie**: suma (g i + g j) po niebieskich parach = Σ_i d_i · g i -/
theorem suma_par {red : Nat → Nat → Bool} (hs : Symm red) (g : Nat → Nat) : ∀ S : List Nat, S.Nodup →
    (((paryL S).filter (fun e => !red e.1 e.2)).map (fun e => g e.1 + g e.2)).sum = (S.map (fun i => dS red S i * g i)).sum
  | [], _ => rfl
  | x :: S, hn => by
    have hxS := (List.nodup_cons.mp hn).1
    have ih := suma_par hs g S (List.nodup_cons.mp hn).2
    have hx : dS red (x :: S) x = (S.filter (fun j => !red x j)).length := by
      unfold dS; simp only [List.filter_cons, bne_self_eq_false, Bool.false_and]; simp only [Bool.false_eq_true, ite_false]
      congr 1; apply List.filter_congr; intro j hj
      have : j ≠ x := fun e => hxS (e ▸ hj)
      simp [this]
    have hi : ∀ i ∈ S, dS red (x :: S) i = dS red S i + (if !red x i then 1 else 0) := by
      intro i hiS
      have hix : (x != i) = true := by simp; exact fun e => hxS (e ▸ hiS)
      unfold dS
      have hxi : (x != i) = true := hix
      have hsym : red i x = red x i := hs i x
      by_cases hr : red x i = true
      · simp [List.filter_cons, hxi, hr, hsym]
      · simp [List.filter_cons, hxi, hr, hsym]
    have hA : (((S.map (fun y => (x, y))).filter (fun e => !red e.1 e.2)).map (fun e => g e.1 + g e.2)).sum
        = (S.map (fun y => if !red x y then g x + g y else 0)).sum := by
      rw [List.filter_map, List.map_map, suma_filtr]; rfl
    have hA2 : (S.map (fun y => if !red x y then g x + g y else 0)).sum
        = (S.map (fun y => if !red x y then g x else 0)).sum + (S.map (fun y => if !red x y then g y else 0)).sum := by
      rw [← suma_dod]; exact suma_eq _ _ S (fun y _ => by split <;> simp)
    have hA3 : (S.map (fun y => if !red x y then g x else 0)).sum = (S.filter (fun j => !red x j)).length * g x := by
      rw [dl_ind, suma_ind_mul]
    have hB : (S.map (fun i => dS red (x :: S) i * g i)).sum
        = (S.map (fun i => dS red S i * g i)).sum + (S.map (fun y => if !red x y then g y else 0)).sum := by
      rw [← suma_dod]; exact suma_eq _ _ S (fun i hiS => by rw [hi i hiS, Nat.add_mul]; split <;> simp)
    show (((S.map (fun y => (x, y)) ++ paryL S).filter (fun e => !red e.1 e.2)).map (fun e => g e.1 + g e.2)).sum
      = ((x :: S).map (fun i => dS red (x :: S) i * g i)).sum
    rw [List.filter_append, List.map_append, List.sum_append, hA, hA2, hA3, ih, List.map_cons, List.sum_cons, hB, hx]
    omega

theorem suma_mul_c {α : Type} (c : Nat) (f : α → Nat) : ∀ L : List α, (L.map (fun i => c * f i)).sum = c * (L.map f).sum
  | [] => by simp
  | a :: L => by simp [suma_mul_c c f L, Nat.mul_add]

/-! ### Przejście od grafu: ustawienie C1 -/

/-- czerwone krawędzie kolumny i do A -/
def pk (red : Nat → Nat → Bool) (A : List Nat) (i : Nat) : Nat := (A.filter (fun a => red a i)).length
/-- wspólni czerwoni sąsiedzi pary i j w A -/
def rk (red : Nat → Nat → Bool) (A : List Nat) (i j : Nat) : Nat := (A.filter (fun a => red a i && red a j)).length

theorem dl_bez {S : List Nat} (hS : S.Nodup) {i : Nat} (hi : i ∈ S) : (S.filter (· != i)).length + 1 = S.length := by
  induction S with
  | nil => simp at hi
  | cons x S ih =>
    have hx := List.nodup_cons.mp hS
    rcases List.mem_cons.mp hi with h | hi'
    · subst h
      have e : S.filter (· != i) = S := by
        apply List.filter_eq_self.mpr; intro j hj; have : j ≠ i := fun e => hx.1 (e ▸ hj); simp [this]
      simp [e]
    · have hxi : x ≠ i := fun e => hx.1 (e ▸ hi')
      have := ih hx.2 hi'
      simp [List.filter_cons, hxi]; omega

theorem dl_dwa (c q : Nat → Bool) : ∀ L : List Nat,
    (L.filter (fun j => c j && q j)).length + (L.filter (fun j => c j && !q j)).length = (L.filter c).length
  | [] => rfl
  | a :: L => by
    have := dl_dwa c q L
    by_cases hc : c a = true <;> by_cases hq : q a = true <;> simp [List.filter_cons, hc, hq] <;> omega

theorem dl_filtr_and {α : Type} (f g : α → Bool) : ∀ L : List α,
    (L.filter (fun e => f e && g e)).length = ((L.filter f).map (fun e => if g e then 1 else 0)).sum
  | [] => rfl
  | a :: L => by
    have := dl_filtr_and f g L
    by_cases hf : f a = true <;> by_cases hg : g a = true <;> simp [List.filter_cons, hf, hg, this] <;> omega

section C1
variable {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
  (hr5 : ¬ HasRed red V 5) (hb5 : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V)
  {S : List Nat} (hSn : S.Nodup) (hSB : ∀ y ∈ S, y ∈ Bl red V v) (hS4 : ¬ HasRed red S 4)

include hs hb5 hv hSB in
/-- w S nie ma niebieskiej K4 (z v dałaby niebieską K5) -/
theorem S_bez_nieb4 : ¬ HasBlue red S 4 := by
  rintro ⟨K, hKS, hKl, hK⟩
  apply hb5
  refine ⟨v :: K, ?_, by simp [hKl], extend_blue red hs v K hK ?_ ?_⟩
  · intro x hx; rcases List.mem_cons.mp hx with h | hx
    · rw [h]; exact hv
    · exact (mem_Bl.mp (hSB x (hKS x hx))).1
  · intro h; exact (mem_Bl.mp (hSB v (hKS v h))).2.1 rfl
  · intro x hx; exact (mem_Bl.mp (hSB x (hKS x hx))).2.2

theorem A_rozl {a : Nat} (ha : a ∈ redNbhd red V v) {i : Nat} (hi : i ∈ Bl red V v) : a ≠ i := by
  intro e; subst e
  have h1 := List.mem_filter.mp ha
  have := (mem_Bl.mp hi).2.2
  simp at h1; rw [h1.2.2] at this; exact absurd this (by simp)

include hs hV hr5 hb5 hv hSB in
/-- **kolumna**: p i ≥ |A| − 17 -/
theorem kolumna_7 {i : Nat} (hi : i ∈ S) : (redNbhd red V v).length ≤ pk red (redNbhd red V v) i + 17 := by
  have hiV := (mem_Bl.mp (hSB i hi)).1
  have h := pokrycie_wierzcholek hs hV hr5 hb5 hv (X := [i]) ⟨by simp, by simp⟩ (by simp [hiV]) rfl
  have e : (redNbhd red V v).filter (fun a => !decide (a ∈ [i]) && [i].all (fun x => !red a x)) =
      (redNbhd red V v).filter (fun a => !red a i) := by
    apply List.filter_congr; intro a ha
    have := A_rozl ha (hSB i hi); simp [this]
  rw [e] at h
  have := len_split (fun a => red a i) (redNbhd red V v)
  unfold pk; omega

include hs hV hr5 hb5 hv hSB in
/-- **para**: dla niebieskiej pary i j w S: p i + p j ≥ |A| − 8 + r i j -/
theorem para_16 {i j : Nat} (hi : i ∈ S) (hj : j ∈ S) (hij : i ≠ j) (hb : red i j = false) :
    (redNbhd red V v).length + rk red (redNbhd red V v) i j ≤ pk red (redNbhd red V v) i + pk red (redNbhd red V v) j + 8 := by
  have hiV := (mem_Bl.mp (hSB i hi)).1
  have hjV := (mem_Bl.mp (hSB j hj)).1
  have hX : BlueClique red [i, j] := by
    refine ⟨by simp [hij], ?_⟩
    intro a ha b hb' hab; simp at ha hb'
    rcases ha with rfl | rfl <;> rcases hb' with rfl | rfl
    · exact absurd rfl hab
    · exact hb
    · rw [hs]; exact hb
    · exact absurd rfl hab
  have h := pokrycie_para hs hV hr5 hb5 hv hX (by intro x hx; simp at hx; rcases hx with rfl | rfl <;> assumption) rfl
  have e : (redNbhd red V v).filter (fun a => !decide (a ∈ [i, j]) && [i, j].all (fun x => !red a x)) =
      (redNbhd red V v).filter (fun a => !red a i && !red a j) := by
    apply List.filter_congr; intro a ha
    have h1 := A_rozl ha (hSB i hi); have h2 := A_rozl ha (hSB j hj); simp [h1, h2]
  rw [e] at h
  unfold pk rk
  rw [dl_ind] at h; rw [dl_ind, dl_ind, dl_ind]
  have hsum := suma_eq (fun a => ((if red a i = true then 1 else 0) + (if red a j = true then 1 else 0)) + (if (!red a i && !red a j) = true then 1 else 0))
    (fun a => (if (red a i && red a j) = true then 1 else 0) + 1) (redNbhd red V v)
    (fun a _ => by cases red a i <;> cases red a j <;> rfl)
  rw [suma_dod, suma_dod, suma_dod, suma_stala'] at hsum
  omega

include hs hb5 hSB hS4 hSn hv in
/-- **stopnie w S**: niebieski stopień każdego i ∈ S jest między 6 a 8 (z R(3,4) = 9) -/
theorem stopien_S {i : Nat} (hi : i ∈ S) (hS15 : S.length = 15) : 6 ≤ dS red S i ∧ dS red S i ≤ 8 := by
  have hb4 := S_bez_nieb4 hs hb5 hv hSB
  have w1 := blue_degree_window 3 3 9 (ramsey_symm 3 4 9 R34_eq_9.1) red hs S hSn hS4 hb4 i hi
  have w2 := blue_degree_window 3 3 9 (ramsey_symm 3 4 9 R34_eq_9.1) (fun x y => !red x y) (compl_symm hs) S hSn
    (fun h => hb4 (hasRed_compl h)) (fun h => hS4 (by
      obtain ⟨K, h1, h2, h3, h4⟩ := h; exact ⟨K, h1, h2, h3, fun x hx y hy hxy => by simpa using h4 x hx y hy hxy⟩)) i hi
  simp only [Bool.not_not] at w2
  have e := dl_dwa (· != i) (fun j => red i j) S
  have e2 := dl_bez hSn hi
  unfold dS; omega

end C1

/-- per kolumna: d · p + 64 ≤ 8 d + 8 p + 2·[p = 7] (6 ≤ d ≤ 8, p ≥ 7) -/
theorem kolumna_arytm (d p : Nat) (h1 : 6 ≤ d) (h2 : d ≤ 8) (h3 : 7 ≤ p) :
    d * p + 64 ≤ 8 * d + 8 * p + 2 * (if p == 7 then 1 else 0) := by
  have : d = 6 ∨ d = 7 ∨ d = 8 := by omega
  by_cases hp : p = 7
  · subst hp; rcases this with rfl | rfl | rfl <;> decide
  · have : (p == 7) = false := by simp [hp]
    rw [this]; rcases ‹d = 6 ∨ d = 7 ∨ d = 8› with rfl | rfl | rfl <;> simp <;> omega

/-- **C1, algebra połączeń (GPT, 31.12.2026)**: dobre kolorowanie, |A| = 24, S ⊆ B, |S| = 15, S bez czerwonej K4 ⇒ co najmniej
    126 z 360 krawędzi między A i S jest czerwonych. Pełny dowód od grafu: kolumny (R(4,4)), pary (R(3,4)), stopnie w S (R(3,4)),
    wiersze (zachłanna czerwona klika ≤ 3), podwójne zliczanie, suma ważona stopniami. -/
theorem c1_126 {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr5 : ¬ HasRed red V 5) (hb5 : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V)
    {S : List Nat} (hSn : S.Nodup) (hSB : ∀ y ∈ S, y ∈ Bl red V v) (hS4 : ¬ HasRed red S 4)
    (hA : (redNbhd red V v).length = 24) (hS15 : S.length = 15) :
    126 ≤ (S.map (fun i => pk red (redNbhd red V v) i)).sum := by
  -- skróty
  have hBP : ∀ e ∈ (paryL S).filter (fun e => !red e.1 e.2), e.1 ∈ S ∧ e.2 ∈ S ∧ e.1 ≠ e.2 ∧ red e.1 e.2 = false := by
    intro e he
    have h := List.mem_filter.mp he
    obtain ⟨h1, h2, h3⟩ := mem_paryL hSn h.1
    exact ⟨h1, h2, h3, by simpa using h.2⟩
  -- (1) W = Σ po niebieskich parach (p i + p j)
  have hW := suma_par hs (fun i => pk red (redNbhd red V v) i) S hSn
  -- (2) Σ d = 2 |BP|
  have hD : (S.map (fun i => dS red S i)).sum = 2 * ((paryL S).filter (fun e => !red e.1 e.2)).length := by
    have h := suma_par hs (fun _ => 1) S hSn
    simp only [Nat.mul_one] at h
    rw [suma_stala'] at h; omega
  -- (3) pary: Σ (p i + p j + 8) ≥ Σ (24 + r i j)
  have hL := suma_le (fun e => 24 + rk red (redNbhd red V v) e.1 e.2)
    (fun e => (pk red (redNbhd red V v) e.1 + pk red (redNbhd red V v) e.2) + 8) ((paryL S).filter (fun e => !red e.1 e.2))
    (fun e he => by
      obtain ⟨h1, h2, h3, h4⟩ := hBP e he
      have := para_16 hs hV hr5 hb5 hv hSB h1 h2 h3 h4; omega)
  rw [suma_dod, suma_dod, suma_stala', suma_stala'] at hL
  -- (4) L = Σ_a e_B(R_a)
  have hL2 : (((paryL S).filter (fun e => !red e.1 e.2)).map (fun e => rk red (redNbhd red V v) e.1 e.2)).sum =
      ((redNbhd red V v).map (fun a => ((paryL S).filter (fun e => !red e.1 e.2 && (red a e.1 && red a e.2))).length)).sum := by
    unfold rk
    rw [suma_eq (fun e : Nat × Nat => (List.filter (fun a => red a e.1 && red a e.2) (redNbhd red V v)).length)
      (fun e : Nat × Nat => ((redNbhd red V v).map (fun a => if (red a e.1 && red a e.2) = true then 1 else 0)).sum) _
      (fun e _ => dl_ind _ _), ← suma_zamiana (fun a (e : Nat × Nat) => if (red a e.1 && red a e.2) = true then 1 else 0)]
    exact suma_eq _ _ _ (fun a _ => (dl_filtr_and _ _ _).symm)
  -- (5) wiersze: |R_a| ≤ 3 + e_B(R_a)
  have hR := suma_le (fun a => (S.filter (fun i => red a i)).length)
    (fun a => 3 + ((paryL S).filter (fun e => !red e.1 e.2 && (red a e.1 && red a e.2))).length) (redNbhd red V v)
    (fun a _ => by have := wiersz_3 hs hSn hS4 (fun i => red a i); simp only [Bool.and_assoc] at this; exact this)
  rw [suma_dod, suma_stala', hA] at hR
  -- (6) P = Σ_a |R_a|
  have hP : (S.map (fun i => pk red (redNbhd red V v) i)).sum = ((redNbhd red V v).map (fun a => (S.filter (fun i => red a i)).length)).sum := by
    unfold pk
    rw [suma_eq _ (fun i => ((redNbhd red V v).map (fun a => if red a i then 1 else 0)).sum) _ (fun i _ => dl_ind _ _), ← suma_zamiana]
    exact suma_eq _ _ _ (fun a _ => (dl_ind _ _).symm)
  -- (7) górna granica kolumnami
  have hU := suma_le (fun i => dS red S i * pk red (redNbhd red V v) i + 64)
    (fun i => (8 * dS red S i + 8 * pk red (redNbhd red V v) i) + 2 * (if pk red (redNbhd red V v) i == 7 then 1 else 0)) S
    (fun i hi => by
      have h1 := stopien_S hs hb5 hv hSn hSB hS4 hi hS15
      have h2 := kolumna_7 hs hV hr5 hb5 hv hSB hi
      exact kolumna_arytm _ _ h1.1 h1.2 (by omega))
  rw [suma_dod, suma_dod, suma_dod, suma_stala', hS15] at hU
  rw [suma_mul_c, suma_mul_c, suma_mul_c] at hU
  have eta1 : (S.map (pk red (redNbhd red V v))).sum = (S.map (fun i => pk red (redNbhd red V v) i)).sum := rfl
  have eta2 : (S.map (dS red S)).sum = (S.map (fun i => dS red S i)).sum := rfl
  -- (8) z ≤ 3: kolumny z p = 7 tworzą czerwoną klikę w S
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
  omega

end RamseyCore
