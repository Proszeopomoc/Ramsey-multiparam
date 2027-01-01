import RamseyCore.C1Algebra127

/-!
  C1: prawa po stronie czerwonej i drugi moment (wzór GPT dla trójkątów niebieskich; strona czerwona i formalizacja Claude).
  Lean 4 core.

  * `pokrycie_czerwone` (ogólne): X ⊆ B czerwona klika rozmiaru k, D = wierzchołki A czerwone do całego X.
    D nie ma czerwonej K_r przy k + r = 5 (z X dałaby czerwoną K5) ani niebieskiej K5, więc |D| < R(r, 5).
    Czerwona para w S: ≤ 13 wspólnych czerwonych sąsiadów w A (R(3,5) = 14); czerwony trójkąt: ≤ 4 (R(2,5) = 5).
  * `drugi_moment`: jeśli każda krotność k_T ≤ c, to Σ_T k_T (k_T − 1) ≤ (c − 1) Σ_T k_T
    (niebieskie trójkąty: c = 3, `pokrycie_trojkat`; czerwone: c = 4).
  Wszystkie te ograniczenia są spełnione średnio przez losową macierz 1/2 (średnie 6 i 3), więc żadna ich
  kombinacja o stałych wagach nie daje sprzeczności; drugi moment odrzuca rozkład jednostajny, nie wszystkie macierze.
-/

namespace RamseyCore

/-- **pokrycie czerwone**: wierzchołki A czerwone do całej czerwonej kliki X ⊆ B -/
theorem pokrycie_czerwone {r m : Nat} (hR : Ramsey r 5 m) {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat}
    (hV : V.Nodup) (hr5 : ¬ HasRed red V 5) (hb5 : ¬ HasBlue red V 5) {v : Nat} {X : List Nat}
    (hX : RedClique red X) (hXB : ∀ x ∈ X, x ∈ Bl red V v) (hk : X.length + r = 5) :
    ((redNbhd red V v).filter (fun a => X.all (fun x => red a x))).length < m := by
  let D := (redNbhd red V v).filter (fun a => X.all (fun x => red a x))
  have memD : ∀ a ∈ D, a ∈ V ∧ a ∉ X ∧ ∀ x ∈ X, red a x = true := by
    intro a ha
    have h2 := List.mem_filter.mp ha
    have h1 := List.mem_filter.mp h2.1
    have c2 := h2.2
    simp only [List.all_eq_true] at c2
    refine ⟨h1.1, fun hx => ?_, fun x hx => by simpa using c2 x hx⟩
    have := (mem_Bl.mp (hXB a hx)).2.2
    simp at h1; rw [h1.2.2] at this; exact absurd this (by simp)
  have hDn : D.Nodup := (hV.sublist List.filter_sublist).sublist List.filter_sublist
  apply Classical.byContradiction; intro hlt
  rcases hR red hs D hDn (Nat.le_of_not_lt hlt) with ⟨K, hKD, hKl, hK⟩ | ⟨K, hKD, hKl, hK⟩
  · apply hr5
    refine sklej_czerwone hs (S := K) (T := X) hK hX (fun s hs' t ht => (memD s (hKD s hs')).2.2 t ht)
      (fun s hs' ht => (memD s (hKD s hs')).2.1 ht) (by omega) ?_
    intro y hy
    rcases List.mem_append.mp hy with h | h
    · exact (memD y (hKD y h)).1
    · exact (mem_Bl.mp (hXB y h)).1
  · exact hb5 ⟨K, fun x hx => (memD x (hKD x hx)).1, hKl, hK⟩

/-- czerwona para w S: ≤ 13 wspólnych czerwonych sąsiadów w A -/
theorem pokrycie_czerwona_para {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr5 : ¬ HasRed red V 5) (hb5 : ¬ HasBlue red V 5) {v : Nat} {X : List Nat}
    (hX : RedClique red X) (hXB : ∀ x ∈ X, x ∈ Bl red V v) (hk : X.length = 2) :
    ((redNbhd red V v).filter (fun a => X.all (fun x => red a x))).length < 14 :=
  pokrycie_czerwone R35_eq_14.1 hs hV hr5 hb5 hX hXB (by omega)

/-- czerwony trójkąt w S: ≤ 4 wierzchołki A czerwone do całego trójkąta -/
theorem pokrycie_czerwony_trojkat {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr5 : ¬ HasRed red V 5) (hb5 : ¬ HasBlue red V 5) {v : Nat} {X : List Nat}
    (hX : RedClique red X) (hXB : ∀ x ∈ X, x ∈ Bl red V v) (hk : X.length = 3) :
    ((redNbhd red V v).filter (fun a => X.all (fun x => red a x))).length < 5 :=
  pokrycie_czerwone (ramsey_two 4) hs hV hr5 hb5 hX hXB (by omega)

/-- **drugi moment**: krotności ≤ c ⇒ Σ k (k − 1) ≤ (c − 1) Σ k -/
theorem drugi_moment {α : Type} (k : α → Nat) (c : Nat) : ∀ L : List α, (∀ T ∈ L, k T ≤ c) →
    (L.map (fun T => k T * (k T - 1))).sum ≤ (c - 1) * (L.map k).sum
  | [], _ => by simp
  | T :: L, h => by
    have ih := drugi_moment k c L (fun x hx => h x (List.mem_cons_of_mem T hx))
    have hT := h T (List.mem_cons_self ..)
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    have : k T * (k T - 1) ≤ (c - 1) * k T := by
      rw [Nat.mul_comm]; exact Nat.mul_le_mul_right _ (by omega)
    omega

end RamseyCore
