import RamseyCore.ParzystyStopien

/-!
  Próg pełnej krawędzi (pomysł M. Machury: liczyć na tabeli, „najpierw liczby, potem garstka”; Claude, 1.01.2027).
  Pełna krawędź: czerwona, o 4 wspólnych czerwonych sąsiadach. `ProgKrawedzi m`: każdy dobry graf (4,5) na m wierzchołkach ją ma
  (ZAŁOŻENIE obliczeniowe: fałszywe dla m = 22, prawdziwe dla m = 23 i 24, sprawdzone solverem SAT bez certyfikatów).
  Wniosek: dobre K43 bez pełnego trójkąta ma wszystkie stopnie bliskie 21. Lean 4 core.
-/
namespace RamseyCore

def PelnaKrawedz (red : Nat → Nat → Bool) (V : List Nat) : Prop :=
  ∃ a ∈ V, ∃ b ∈ V, a ≠ b ∧ red a b = true ∧ ∃ W : List Nat, W.Nodup ∧ W.length = 4 ∧
    ∀ w ∈ W, w ∈ V ∧ w ≠ a ∧ w ≠ b ∧ red a w = true ∧ red b w = true

def PelnyTrojkat (red : Nat → Nat → Bool) (V : List Nat) : Prop :=
  ∃ v ∈ V, ∃ a ∈ V, ∃ b ∈ V, v ≠ a ∧ v ≠ b ∧ a ≠ b ∧ red v a = true ∧ red v b = true ∧ red a b = true ∧
    ∃ W : List Nat, W.Nodup ∧ W.length = 4 ∧
      ∀ w ∈ W, w ∈ V ∧ w ≠ v ∧ w ≠ a ∧ w ≠ b ∧ red v w = true ∧ red a w = true ∧ red b w = true

def ProgKrawedzi (m : Nat) : Prop :=
  ∀ red, Symm red → ∀ V : List Nat, V.Nodup → V.length = m → ¬ HasRed red V 4 → ¬ HasBlue red V 5 → PelnaKrawedz red V

/-- wierzchołek o czerwonym stopniu co najmniej m leży w pełnym czerwonym trójkącie -/
theorem pelny_z_progu {m : Nat} (hm : ProgKrawedzi m) {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V) (hd : m ≤ (redNbhd red V v).length) :
    PelnyTrojkat red V := by
  have mA : ∀ x ∈ (redNbhd red V v).take m, x ∈ V ∧ x ≠ v ∧ red v x = true := by
    intro x hx
    have := List.mem_filter.mp (List.mem_of_mem_take hx)
    simpa using this
  have nA : ((redNbhd red V v).take m).Nodup := (List.take_sublist _ _).nodup (hV.filter _)
  have r4 : ¬ HasRed red ((redNbhd red V v).take m) 4 := by
    rintro ⟨S, hS, hl, hc⟩
    refine hr (sklej_czerwone hs (S := [v]) (T := S) ⟨by simp, ?_⟩ hc ?_ ?_ (by simp [hl]) ?_)
    · intro a ha b hb' hab
      simp at ha hb'; exact absurd (ha.trans hb'.symm) hab
    · intro s hs' t ht
      simp at hs'; subst hs'; exact (mA t (hS t ht)).2.2
    · intro s hs' ht
      simp at hs'; subst hs'; exact (mA s (hS s ht)).2.1 rfl
    · intro x hx
      rcases List.mem_append.mp hx with h | h
      · simp at h; exact h ▸ hv
      · exact (mA x (hS x h)).1
  have b5 : ¬ HasBlue red ((redNbhd red V v).take m) 5 := by
    rintro ⟨S, hS, hl, hc⟩
    exact hb ⟨S, fun x hx => (mA x (hS x hx)).1, hl, hc⟩
  obtain ⟨a, ha, b, hb', hab, rab, W, nW, lW, hW⟩ := hm red hs _ nA (by rw [List.length_take]; omega) r4 b5
  obtain ⟨a1, a2, a3⟩ := mA a ha
  obtain ⟨b1, b2, b3⟩ := mA b hb'
  refine ⟨v, hv, a, a1, b, b1, a2.symm, b2.symm, hab, a3, b3, rab, W, nW, lW, ?_⟩
  intro w hw
  obtain ⟨w1, w2, w3, w4, w5⟩ := hW w hw
  obtain ⟨u1, u2, u3⟩ := mA w w1
  exact ⟨u1, u2, w2, w3, u3, w4, w5⟩

/-- **dobre K43 bez pełnego trójkąta jest prawie regularne**: przy progu m każdy stopień leży między 43 - m a m - 1 -/
theorem bez_pelnego_prawie_regularne (h45 : Ramsey 4 5 25) {m : Nat} (hm : ProgKrawedzi m)
    (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup) (hl : V.length = 43)
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5)
    (h1 : ¬ PelnyTrojkat red V) (h2 : ¬ PelnyTrojkat (fun x y => !red x y) V) (w : Nat) (hw : w ∈ V) :
    (redNbhd red V w).length < m ∧ 42 < (redNbhd red V w).length + m := by
  have hrc : ¬ HasRed (fun x y => !red x y) V 5 := fun h => hb (hasRed_compl h)
  have hbc : ¬ HasBlue (fun x y => !red x y) V 5 := fun h => hr (hasBlue_compl h)
  obtain ⟨_, _, d3⟩ := stopnie43 h45 red hs V hV hl hr hb w hw
  have e1 : (redNbhd red V w).length = (V.filter (fun x => x != w && red w x)).length := rfl
  have e2 : (blueNbhd red V w).length = (V.filter (fun x => x != w && !red w x)).length := rfl
  have hc : (redNbhd (fun x y => !red x y) V w).length = (blueNbhd red V w).length := by rw [redNbhd_compl]
  have a : ¬ m ≤ (redNbhd red V w).length := fun h => h1 (pelny_z_progu hm hs hV hr hb hw h)
  have b : ¬ m ≤ (redNbhd (fun x y => !red x y) V w).length := fun h => h2 (pelny_z_progu hm (compl_symm hs) hV hrc hbc hw h)
  omega

end RamseyCore
