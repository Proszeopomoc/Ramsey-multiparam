import RamseyCore.Redukcja43

/-!
  Algebra zbiorów kolorowań (pomysł M. Machury; Claude, 31.12.2026), Lean 4 core.

  Każdy warunek to zbiór kolorowań (predykat na `(red, V)`), a każde twierdzenie to zawieranie lub równość zbiorów.
  Cel: pokazać, że zbiór `Dobre 43` jest pusty, składając zawierania. Tu zbieramy w tym języku to, co już udowodnione:
  * `dobre43_w_typach`: Dobre 43 ⊆ (MaStopien 21 ∪ … ∪ MaStopien 24) ∪ (to samo dla dopełnienia);
  * `typ_43_do_42`: Dobre 43 ∩ MaStopien k ⊆ obraz (Dobre 42 ∩ MaStopien k) przez dodanie wierzchołka;
  * `typ24_twarde`: Dobre 42 ∩ MaStopien 24 ⊆ {istnieje v, którego każda niebieska krawędź jest twarda};
  * `pusty_iff`: R(5,5) ≤ 43 ⇔ Dobre 43 = ∅ (dla każdej listy wierzchołków).
  Nowe twierdzenia dopisujemy jako kolejne zawierania; wyrocznią jest Lean, nie autor.
-/

namespace RamseyCore.Zbiory
open RamseyCore

/-- zbiór dobrych kolorowań na n wierzchołkach -/
def Dobre (n : Nat) (red : Nat → Nat → Bool) (V : List Nat) : Prop :=
  Symm red ∧ V.Nodup ∧ V.length = n ∧ ¬ HasRed red V 5 ∧ ¬ HasBlue red V 5

/-- zbiór kolorowań z wierzchołkiem czerwonego stopnia k -/
def MaStopien (k : Nat) (red : Nat → Nat → Bool) (V : List Nat) : Prop :=
  ∃ v ∈ V, (redNbhd red V v).length = k

/-- dopełnienie kolorowania -/
def dop (red : Nat → Nat → Bool) : Nat → Nat → Bool := fun x y => !red x y

/-- zbiór: istnieje wierzchołek, którego każda niebieska krawędź jest twarda -/
def NiebieskieTwarde (red : Nat → Nat → Bool) (V : List Nat) : Prop :=
  ∃ v ∈ V, ∀ u ∈ V, u ≠ v → red v u = false → HasRed (flip red v u) V 5 ∨ HasBlue (flip red v u) V 5

/-- Dobre 43 ⊆ ⋃_{k=21}^{24} (MaStopien k ∪ MaStopien k ∘ dop) -/
theorem dobre43_w_typach (h45 : Ramsey 4 5 25) {red : Nat → Nat → Bool} {V : List Nat} (h : Dobre 43 red V) :
    (MaStopien 21 red V ∨ MaStopien 22 red V ∨ MaStopien 23 red V ∨ MaStopien 24 red V) ∨
    (MaStopien 22 (dop red) V ∨ MaStopien 23 (dop red) V ∨ MaStopien 24 (dop red) V) := by
  obtain ⟨hs, hn, hl, hr, hb⟩ := h
  have hne : V ≠ [] := by intro h; rw [h] at hl; simp at hl
  obtain ⟨v, hv⟩ := List.exists_mem_of_ne_nil V hne
  obtain ⟨d1, d2, d3⟩ := stopnie43 h45 red hs V hn hl hr hb v hv
  have e1 : (redNbhd red V v).length = (V.filter (fun x => x != v && red v x)).length := rfl
  have e2 : (blueNbhd red V v).length = (V.filter (fun x => x != v && !red v x)).length := rfl
  have ec : (redNbhd (dop red) V v).length = (blueNbhd red V v).length := rfl
  by_cases hd : 21 ≤ (redNbhd red V v).length
  · left
    have : (redNbhd red V v).length = 21 ∨ (redNbhd red V v).length = 22 ∨
        (redNbhd red V v).length = 23 ∨ (redNbhd red V v).length = 24 := by omega
    rcases this with h | h | h | h
    · exact Or.inl ⟨v, hv, h⟩
    · exact Or.inr (Or.inl ⟨v, hv, h⟩)
    · exact Or.inr (Or.inr (Or.inl ⟨v, hv, h⟩))
    · exact Or.inr (Or.inr (Or.inr ⟨v, hv, h⟩))
  · right
    have : (blueNbhd red V v).length = 22 ∨ (blueNbhd red V v).length = 23 ∨ (blueNbhd red V v).length = 24 := by
      omega
    rcases this with h | h | h
    · exact Or.inl ⟨v, hv, ec.trans h⟩
    · exact Or.inr (Or.inl ⟨v, hv, ec.trans h⟩)
    · exact Or.inr (Or.inr ⟨v, hv, ec.trans h⟩)

/-- dopełnienie dobrego kolorowania jest dobre -/
theorem dobre_dop {n : Nat} {red : Nat → Nat → Bool} {V : List Nat} (h : Dobre n red V) : Dobre n (dop red) V := by
  obtain ⟨hs, hn, hl, hr, hb⟩ := h
  exact ⟨compl_symm hs, hn, hl, fun h' => hb (hasRed_compl h'), fun h' => hr (hasBlue_compl h')⟩

/-- Dobre 43 ∩ MaStopien k ⊆ obraz (Dobre 42 ∩ MaStopien k): usuwamy niebieskiego sąsiada wierzchołka stopnia k -/
theorem typ_43_do_42 (h45 : Ramsey 4 5 25) (k : Nat) {red : Nat → Nat → Bool} {V : List Nat}
    (h : Dobre 43 red V) (hk : MaStopien k red V) : ∃ W, (∀ x ∈ W, x ∈ V) ∧ Dobre 42 red W ∧ MaStopien k red W := by
  obtain ⟨hs, hn, hl, hr, hb⟩ := h
  obtain ⟨v, hv, hdeg⟩ := hk
  obtain ⟨d1, d2, d3⟩ := stopnie43 h45 red hs V hn hl hr hb v hv
  have hbl : 0 < (V.filter (fun x => x != v && !red v x)).length := by omega
  obtain ⟨w, hw⟩ := List.exists_mem_of_length_pos hbl
  have hwV : w ∈ V := (List.mem_filter.mp hw).1
  have hwc : (w != v && !red v w) = true := (List.mem_filter.mp hw).2
  simp only [Bool.and_eq_true, bne_iff_ne, ne_eq, Bool.not_eq_true'] at hwc
  obtain ⟨hwv, hrw⟩ := hwc
  have hsub : ∀ x ∈ V.erase w, x ∈ V := fun x hx => List.mem_of_mem_erase hx
  refine ⟨V.erase w, hsub, ⟨hs, List.Nodup.erase w hn, by simp [List.length_erase_of_mem hwV, hl],
    fun h' => hr (twarda_rosnie_red red _ V hsub 5 h'), fun h' => hb (twarda_rosnie_blue red _ V hsub 5 h')⟩,
    v, (List.mem_erase_of_ne (fun h => hwv h.symm)).mpr hv, ?_⟩
  have : (redNbhd red (V.erase w) v).length = (redNbhd red V v).length := by
    unfold redNbhd; apply filter_erase_len; simp [hrw]
  rw [this, hdeg]

/-- Dobre 42 ∩ MaStopien 24 ⊆ NiebieskieTwarde (z `twarda_niebieska_przy_pelnym_czerwonym`) -/
theorem typ24_twarde (h45 : Ramsey 4 5 25) {red : Nat → Nat → Bool} {V : List Nat}
    (h : Dobre 42 red V) (hk : MaStopien 24 red V) : NiebieskieTwarde red V := by
  obtain ⟨hs, hn, _, _, _⟩ := h
  obtain ⟨v, hv, hdeg⟩ := hk
  exact ⟨v, hv, fun u hu huv hbl =>
    twarda_niebieska_przy_pelnym_czerwonym 4 4 25 h45 red hs V hn v u hv hu (Ne.symm huv) hbl (by omega)⟩

/-- R(5,5) ≤ 43 ⇔ zbiór Dobre 43 jest pusty (dla każdej listy wierzchołków) -/
theorem pusty_iff : Ramsey 5 5 43 ↔ ∀ red V, ¬ Dobre 43 red V := by
  constructor
  · intro hR red V ⟨hs, hn, hl, hr, hb⟩
    rcases hR red hs V hn (by omega) with h | h
    · exact hr h
    · exact hb h
  · intro h red hs V hV hl
    apply Classical.byContradiction
    intro hno
    have hWn : (V.take 43).Nodup := List.Nodup.sublist (List.take_sublist 43 V) hV
    have hWV : ∀ x ∈ V.take 43, x ∈ V := fun x hx => List.mem_of_mem_take hx
    exact h red (V.take 43) ⟨hs, hWn, by simp; omega,
      fun h' => hno (Or.inl (twarda_rosnie_red red _ V hWV 5 h')),
      fun h' => hno (Or.inr (twarda_rosnie_blue red _ V hWV 5 h'))⟩

end RamseyCore.Zbiory
