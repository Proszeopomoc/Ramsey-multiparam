import RamseyCore.C1Algebra
import RamseyCore.Beta656

/-!
  C1 przenosi się na K43 i na pokrycia (spostrzeżenie GPT, 31.12.2026; sformalizowane przez Claude). Lean 4 core.

  * `c1_43`: jeśli C1 zachodzi dla dobrych K42, to także dla dobrych K43 (usuwamy wierzchołek spoza S ∪ {v}).
  * `c1_pokrycie`: przy C1 każde co najmniej 15 wierzchołków niebieskiego sąsiedztwa zawiera czerwoną K4, czyli
    τ(B) ≥ |B| − 14 (τ = najmniejszy zbiór trafiający wszystkie czerwone K4 w B; τ(B) = |B| − β(B)).
    Dla stopnia 24, 23, 22, 21 w K43 (|B| = 18, 19, 20, 21): τ(B) ≥ 4, 5, 6, 7.
  * `c1_dwie_rozlaczne`: przy C1 i |B| ≥ 19 (stopień ≤ 23 w K43) w B są dwie rozłączne czerwone K4.
  Wszystko warunkowe: C1 jest otwarta.
-/

namespace RamseyCore

/-- C1 dla dobrych K43 (wersja z dowolną liczbą wierzchołków ≥ 42 przez indukcję nie jest potrzebna) -/
def HipotezaC1_43 : Prop :=
  ∀ red, Symm red → ∀ V : List Nat, V.Nodup → V.length = 43 → ¬ HasRed red V 5 → ¬ HasBlue red V 5 →
    ∀ v ∈ V, ∀ S : List Nat, S.Nodup → (∀ x ∈ S, x ∈ V ∧ x ≠ v ∧ red v x = false) → S.length = 15 → HasRed red S 4

theorem c1_43 (h : HipotezaC1) : HipotezaC1_43 := by
  intro red hs V hV hl hr5 hb5 v hv S hSn hSV hS15
  -- wierzchołek w ∉ S, w ≠ v
  obtain ⟨w, hwV, hwv, hwS⟩ : ∃ w ∈ V, w ≠ v ∧ w ∉ S := by
    apply Classical.byContradiction; intro hne
    have hsub : ∀ x ∈ V, x ∈ v :: S := by
      intro x hx
      apply Classical.byContradiction; intro hn
      simp only [List.mem_cons, not_or] at hn
      exact hne ⟨x, hx, hn.1, hn.2⟩
    have := dl_podzbioru V (v :: S) hV hsub
    simp at this; omega
  let V' := V.filter (· != w)
  have hV'n : V'.Nodup := hV.sublist List.filter_sublist
  have hV'l : V'.length = 42 := by have := dl_bez hV hwV; show (V.filter (· != w)).length = 42; omega
  have hsub : ∀ x ∈ V', x ∈ V := fun x hx => (List.mem_filter.mp hx).1
  have hr5' : ¬ HasRed red V' 5 := fun ⟨K, h1, h2, h3⟩ => hr5 ⟨K, fun x hx => hsub x (h1 x hx), h2, h3⟩
  have hb5' : ¬ HasBlue red V' 5 := fun ⟨K, h1, h2, h3⟩ => hb5 ⟨K, fun x hx => hsub x (h1 x hx), h2, h3⟩
  have hvV' : v ∈ V' := List.mem_filter.mpr ⟨hv, by simp [Ne.symm hwv]⟩
  refine h red hs V' hV'n hV'l hr5' hb5' v hvV' S hSn (fun x hx => ?_) hS15
  obtain ⟨h1, h2, h3⟩ := hSV x hx
  have : x ≠ w := fun e => hwS (e ▸ hx)
  exact ⟨List.mem_filter.mpr ⟨h1, by simp [this]⟩, h2, h3⟩

/-- β ≤ 14 przenosi się na każdy większy podzbiór -/
theorem beta_wiekszy {red : Nat → Nat → Bool} {B : List Nat}
    (h15 : ∀ S : List Nat, S.Nodup → (∀ x ∈ S, x ∈ B) → S.length = 15 → HasRed red S 4)
    {U : List Nat} (hU : U.Nodup) (hUB : ∀ x ∈ U, x ∈ B) (hl : 15 ≤ U.length) : HasRed red U 4 := by
  obtain ⟨K, h1, h2, h3⟩ := h15 (U.take 15) (hU.sublist (List.take_sublist _ _))
    (fun x hx => hUB x (List.mem_of_mem_take hx)) (by simp; omega)
  exact ⟨K, fun x hx => List.mem_of_mem_take (h1 x hx), h2, h3⟩

/-- **τ(B) ≥ |B| − 14** (przy C1 w K43): usunięcie dowolnego H, po którym zostaje ≥ 15 wierzchołków B, zostawia czerwoną K4 -/
theorem c1_pokrycie (h : HipotezaC1_43) {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hl : V.length = 43) (hr5 : ¬ HasRed red V 5) (hb5 : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V) (H : List Nat)
    (hH : 15 ≤ ((Bl red V v).filter (fun x => !decide (x ∈ H))).length) :
    HasRed red ((Bl red V v).filter (fun x => !decide (x ∈ H))) 4 := by
  apply beta_wiekszy (B := Bl red V v) (fun S hSn hSB hS15 => h red hs V hV hl hr5 hb5 v hv S hSn
    (fun x hx => mem_Bl.mp (hSB x hx)) hS15)
    ((hV.sublist List.filter_sublist).sublist List.filter_sublist) (fun x hx => (List.mem_filter.mp hx).1) hH

/-- **dwie rozłączne czerwone K4** w B przy C1 i |B| ≥ 19 (stopień ≤ 23 w K43) -/
theorem c1_dwie_rozlaczne (h : HipotezaC1_43) {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hl : V.length = 43) (hr5 : ¬ HasRed red V 5) (hb5 : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V)
    (hB : 19 ≤ (Bl red V v).length) :
    ∃ K1 K2 : List Nat, (∀ x ∈ K1, x ∈ Bl red V v) ∧ K1.length = 4 ∧ RedClique red K1 ∧
      (∀ x ∈ K2, x ∈ Bl red V v) ∧ K2.length = 4 ∧ RedClique red K2 ∧ ∀ x ∈ K1, x ∉ K2 := by
  have hBn : (Bl red V v).Nodup := hV.sublist List.filter_sublist
  have hall := c1_pokrycie h hs hV hl hr5 hb5 hv []
  have e0 : (Bl red V v).filter (fun x => !decide (x ∈ ([] : List Nat))) = Bl red V v := by
    apply List.filter_eq_self.mpr; intro x _; simp
  rw [e0] at hall
  obtain ⟨K1, h11, h12, h13⟩ := hall (by omega)
  have h2 := c1_pokrycie h hs hV hl hr5 hb5 hv K1 (by
    have e := len_split (fun x => decide (x ∈ K1)) (Bl red V v)
    have : ((Bl red V v).filter (fun x => decide (x ∈ K1))).length ≤ K1.length :=
      dl_podzbioru _ _ (hBn.sublist List.filter_sublist) (fun x hx => of_decide_eq_true (List.mem_filter.mp hx).2)
    omega)
  obtain ⟨K2, h21, h22, h23⟩ := h2
  refine ⟨K1, K2, h11, h12, h13, fun x hx => (List.mem_filter.mp (h21 x hx)).1, h22, h23, ?_⟩
  intro x hx1 hx2
  have := (List.mem_filter.mp (h21 x hx2)).2
  simp [hx1] at this

end RamseyCore
