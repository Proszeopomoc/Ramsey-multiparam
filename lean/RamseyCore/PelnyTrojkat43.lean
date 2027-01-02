import RamseyCore.PelnaKrawedz
import RamseyCore.PrawoLiczb

/-!
  Każde dobre K43 zawiera pełny trójkąt (Claude, 2.01.2027; droga M. Machury: najpierw liczby, potem garstka).
  Dwa ZAŁOŻENIA obliczeniowe: próg pełnej krawędzi ≤ 23 (`ProgKrawedzi 23`) i mała liczba krawędzi bez pełnej krawędzi (`MaloKrawedzi`):
  najwyżej 99 przy 21 wierzchołkach i najwyżej 100 przy 20 i 22. Reszta to rachunek na liczbach: bilans wymaga 199,5 albo 201. Lean 4 core.
-/
namespace RamseyCore

/-- 2·(krawędzie) w dobrym grafie (4,5) bez pełnej krawędzi: ≤ 200 przy 20 i 22 wierzchołkach, ≤ 198 przy 21 -/
def MaloKrawedzi : Prop :=
  ∀ red, Symm red → ∀ U : List Nat, U.Nodup → ¬ HasRed red U 4 → ¬ HasBlue red U 5 → ¬ PelnaKrawedz red U →
    ((U.length = 20 ∨ U.length = 22) → eW red U ≤ 200) ∧ (U.length = 21 → eW red U ≤ 198)

/-- pełna krawędź w czerwonym sąsiedztwie v daje pełny trójkąt -/
theorem pelny_z_krawedzi {red : Nat → Nat → Bool} {V : List Nat} {v : Nat} (hv : v ∈ V)
    (h : PelnaKrawedz red (redNbhd red V v)) : PelnyTrojkat red V := by
  have mA : ∀ x ∈ redNbhd red V v, x ∈ V ∧ x ≠ v ∧ red v x = true := by
    intro x hx
    simpa using List.mem_filter.mp hx
  obtain ⟨a, ha, b, hb', hab, rab, W, nW, lW, hW⟩ := h
  obtain ⟨a1, a2, a3⟩ := mA a ha
  obtain ⟨b1, b2, b3⟩ := mA b hb'
  refine ⟨v, hv, a, a1, b, b1, a2.symm, b2.symm, hab, a3, b3, rab, W, nW, lW, ?_⟩
  intro w hw
  obtain ⟨w1, w2, w3, w4, w5⟩ := hW w hw
  obtain ⟨u1, u2, u3⟩ := mA w w1
  exact ⟨u1, u2, w2, w3, u3, w4, w5⟩

/-- **każde dobre K43 zawiera pełny trójkąt** (w jednym z kolorów), przy dwóch założeniach obliczeniowych -/
theorem K43_ma_pelny_trojkat (h45 : Ramsey 4 5 25) (h23 : ProgKrawedzi 23) (hE : MaloKrawedzi)
    (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup) (hl : V.length = 43)
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) :
    PelnyTrojkat red V ∨ PelnyTrojkat (fun x y => !red x y) V := by
  apply Classical.byContradiction
  intro hno
  have h1 : ¬ PelnyTrojkat red V := fun h => hno (Or.inl h)
  have h2 : ¬ PelnyTrojkat (fun x y => !red x y) V := fun h => hno (Or.inr h)
  have hne : V ≠ [] := by intro h; rw [h] at hl; simp at hl
  obtain ⟨v, hv, hf⟩ := filtr hs V hV hne
  have hd := bez_pelnego_prawie_regularne h45 h23 red hs V hV hl hr hb h1 h2 v hv
  obtain ⟨_, _, d3⟩ := rozmiary 3 3 25 25 h45 (ramsey_symm _ _ _ h45) hs hV hr hb hv
  have g1 := redNbhd_good 4 4 red hs V hr hb v hv
  have g2 := blueNbhd_good 4 4 red hs V hr hb v hv
  have a := hE red hs _ (nodup_filter _ V hV) g1.1 g1.2 (fun h => h1 (pelny_z_krawedzi hv h))
  have b := hE _ (compl_symm hs) (blueNbhd red V v) (nodup_filter _ V hV) (fun h => g2.2 (hasRed_compl h))
    (fun h => g2.1 (hasBlue_compl h)) (fun h => h2 (pelny_z_krawedzi hv (by rw [redNbhd_compl]; exact h)))
  rw [hl] at hf d3
  change ((redNbhd red V v).length = 20 ∨ (redNbhd red V v).length = 22 → eW red (redNbhd red V v) ≤ 200) ∧
    ((redNbhd red V v).length = 21 → eW red (redNbhd red V v) ≤ 198) at a
  generalize eW red (redNbhd red V v) = x at *
  generalize eW (fun x y => !red x y) (blueNbhd red V v) = y at *
  generalize (redNbhd red V v).length = d at *
  generalize (blueNbhd red V v).length = m at *
  have hm : m = 42 - d := by omega
  subst hm
  have : d = 20 ∨ d = 21 ∨ d = 22 := by omega
  rcases this with h | h | h <;> subst h <;> simp at a b hf <;> omega

end RamseyCore
