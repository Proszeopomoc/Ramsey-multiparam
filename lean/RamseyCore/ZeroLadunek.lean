import RamseyCore.Sklejanie
import RamseyCore.Zamrozenie

/-!
  Ładunek zero ⇒ pełne zamrożenie (Claude, 28.12.2026), Lean 4 core.

  Jeśli R(s+1,t+1) = R(s,t+1) + R(s+1,t), czyli ładunek c(s+1,t+1) = 0, to na n = R − 1 wierzchołkach
  stopnie są wymuszone (`forced_regular`), a zmiana koloru jednej krawędzi zmienia stopień jej końca o 1.
  Zatem **każde** dobre kolorowanie brzegowe jest rozwiązaniem izolowanym (Zdeborová–Mézard),
  bez znajomości katalogu i bez sprawdzania izomorfizmów.

  Przykłady: (3,3) na 5, (3,5) na 13, (4,4) na 17 wierzchołkach. Odwrotność nie zachodzi:
  (3,9) ma ładunek 1, a jego jedyny graf brzegowy też jest izolowany (pomiar w research/claude/skupiska/).
-/

namespace RamseyCore

theorem flip_symm {c : Nat → Nat → Bool} (hs : Symm c) (u v : Nat) : Symm (flip c u v) := by
  intro x y
  unfold flip
  by_cases h1 : x = u ∧ y = v
  · obtain ⟨rfl, rfl⟩ := h1; simp [hs x y]
  · by_cases h2 : x = v ∧ y = u
    · obtain ⟨rfl, rfl⟩ := h2; simp [hs x y]
    · have h3 : ¬ (y = u ∧ x = v) := fun ⟨a, b⟩ => h2 ⟨b, a⟩
      have h4 : ¬ (y = v ∧ x = u) := fun ⟨a, b⟩ => h1 ⟨b, a⟩
      simp [h1, h2, h3, h4, hs x y]

theorem flip_off {c : Nat → Nat → Bool} {u v x : Nat} (huv : u ≠ v) (hx : x ≠ v) :
    flip c u v u x = c u x := by
  unfold flip
  have : ¬ ((u = u ∧ x = v) ∨ (u = v ∧ x = u)) := by
    intro h; rcases h with ⟨_, h⟩ | ⟨h, _⟩
    · exact hx h
    · exact huv h
  rw [if_neg this]

theorem flip_on {c : Nat → Nat → Bool} (u v : Nat) : flip c u v u v = !c u v := by
  unfold flip; simp

/-- odwrócenie krawędzi {u,v} zmienia czerwony stopień u dokładnie o 1 -/
theorem rdeg_flip (c : Nat → Nat → Bool) (u v : Nat) (huv : u ≠ v) (V : List Nat) (hV : V.Nodup)
    (hv : v ∈ V) :
    (c u v = true → (redNbhd (flip c u v) V u).length + 1 = (redNbhd c V u).length) ∧
    (c u v = false → (redNbhd (flip c u v) V u).length = (redNbhd c V u).length + 1) := by
  induction V with
  | nil => simp at hv
  | cons a W ih =>
    have hW := List.nodup_cons.mp hV
    by_cases hav : a = v
    · subst hav
      have hcong : W.filter (fun x => x != u && flip c u a u x) = W.filter (fun x => x != u && c u x) := by
        apply List.filter_congr
        intro x hx
        have : x ≠ a := fun h => hW.1 (h ▸ hx)
        rw [flip_off huv this]
      have hau : (a != u) = true := by simp; exact fun h => huv h.symm
      unfold redNbhd
      simp only [List.filter_cons, flip_on, hau, Bool.true_and]
      rw [hcong]
      constructor
      · intro h; simp [h]
      · intro h; simp [h]
    · have hvW : v ∈ W := by
        simp at hv; rcases hv with h | h
        · exact absurd h.symm hav
        · exact h
      obtain ⟨ih1, ih2⟩ := ih hW.2 hvW
      have hfa : flip c u v u a = c u a := flip_off huv hav
      unfold redNbhd at ih1 ih2 ⊢
      simp only [List.filter_cons, hfa]
      constructor
      · intro h; have := ih1 h; split <;> simp_all
      · intro h; have := ih2 h; split <;> simp_all

/-- ładunek zero ⇒ każda krawędź każdego kolorowania brzegowego jest zamrożona -/
theorem zero_charge_frozen (s t a b : Nat) (ha1 : 1 ≤ a) (hb1 : 1 ≤ b)
    (ha : Ramsey s (t + 1) a) (hb : Ramsey (s + 1) t b)
    (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (hV : V.Nodup) (hn : V.length = a + b - 1)
    (hr : ¬ HasRed c V (s + 1)) (hbl : ¬ HasBlue c V (t + 1))
    (u v : Nat) (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v) :
    HasRed (flip c u v) V (s + 1) ∨ HasBlue (flip c u v) V (t + 1) := by
  apply Classical.byContradiction
  intro hno
  have hr' : ¬ HasRed (flip c u v) V (s + 1) := fun h => hno (Or.inl h)
  have hb' : ¬ HasBlue (flip c u v) V (t + 1) := fun h => hno (Or.inr h)
  have d1 := (forced_regular s t a b ha1 hb1 ha hb c hs V hV hn hr hbl u hu).1
  have d2 := (forced_regular s t a b ha1 hb1 ha hb (flip c u v) (flip_symm hs u v) V hV hn hr' hb' u hu).1
  obtain ⟨f1, f2⟩ := rdeg_flip c u v huv V hV hv
  cases h : c u v
  · have := f2 h; omega
  · have := f1 h; omega

/-- (3,3) na 5 wierzchołkach: każde dobre kolorowanie jest izolowane -/
theorem R33_boundary_isolated (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (hV : V.Nodup)
    (hn : V.length = 5) (hr : ¬ HasRed c V 3) (hb : ¬ HasBlue c V 3)
    (u v : Nat) (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v) :
    HasRed (flip c u v) V 3 ∨ HasBlue (flip c u v) V 3 :=
  zero_charge_frozen 2 2 3 3 (by omega) (by omega) (ramsey_two 2) (ramsey_symm _ _ _ (ramsey_two 2))
    c hs V hV hn hr hb u v hu hv huv

/-- (3,5) na 13 wierzchołkach: każde dobre kolorowanie jest izolowane -/
theorem R35_boundary_isolated (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (hV : V.Nodup)
    (hn : V.length = 13) (hr : ¬ HasRed c V 3) (hb : ¬ HasBlue c V 5)
    (u v : Nat) (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v) :
    HasRed (flip c u v) V 3 ∨ HasBlue (flip c u v) V 5 :=
  zero_charge_frozen 2 4 5 9 (by omega) (by omega) (ramsey_two 4) R34_le_9
    c hs V hV hn hr hb u v hu hv huv

/-- (4,4) na 17 wierzchołkach: każde dobre kolorowanie jest izolowane -/
theorem R44_boundary_isolated (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (hV : V.Nodup)
    (hn : V.length = 17) (hr : ¬ HasRed c V 4) (hb : ¬ HasBlue c V 4)
    (u v : Nat) (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v) :
    HasRed (flip c u v) V 4 ∨ HasBlue (flip c u v) V 4 :=
  zero_charge_frozen 3 3 9 9 (by omega) (by omega) R34_le_9 (ramsey_symm _ _ _ R34_le_9)
    c hs V hV hn hr hb u v hu hv huv

end RamseyCore
