import RamseyCore.Luz

/-!
  Dwie twarde krawędzie nie odblokują się nawzajem (Claude, 29.12.2026), Lean 4 core.

  Obserwacja liczbowa (GPT dla (5,5,42); Claude na Actions dla 12 rodzin z katalogami): nie ma ani jednej pary
  (krawędź czerwona twarda, krawędź niebieska twarda), której jednoczesne przełożenie zachowuje dobroć.
  Tu: to jest twierdzenie dla każdego dobrego (S,T)-kolorowania.

  Dowód. Przełożenie twardej czerwonej ab daje niebieską K_T (świadka) K; w c jej nie było, więc a, b ∈ K.
  Przełożenie twardej niebieskiej xy daje czerwoną K_S świadka L, z x, y ∈ L. Przy przełożeniu obu naraz K przeżywa,
  chyba że x, y ∈ K; L przeżywa, chyba że a, b ∈ L. Gdy oba giną, {a,b,x,y} ⊆ K ∩ L, a wśród tych wierzchołków jest para
  różna od ab i od xy: w K jest niebieska, w L czerwona — sprzeczność. (Dwie twarde tego samego koloru: trywialnie.)
-/

namespace RamseyCore

theorem flip_poza (f : Nat → Nat → Bool) (u v : Nat) (K : List Nat) (h : ¬ (u ∈ K ∧ v ∈ K))
    (p q : Nat) (hp : p ∈ K) (hq : q ∈ K) : flip f u v p q = f p q := by
  apply flip_other
  intro hh
  rcases hh with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · exact h ⟨h1 ▸ hp, h2 ▸ hq⟩
  · exact h ⟨h2 ▸ hq, h1 ▸ hp⟩

theorem flip_cong (f g : Nat → Nat → Bool) (u v p q : Nat) (h : f p q = g p q) :
    flip f u v p q = flip g u v p q := by
  unfold flip; rw [h]

theorem blue_przenies (f g : Nat → Nat → Bool) (K : List Nat) (hK : BlueClique f K)
    (heq : ∀ p ∈ K, ∀ q ∈ K, g p q = f p q) : BlueClique g K :=
  ⟨hK.1, fun p hp q hq hne => by rw [heq p hp q hq]; exact hK.2 p hp q hq hne⟩

theorem red_przenies (f g : Nat → Nat → Bool) (K : List Nat) (hK : RedClique f K)
    (heq : ∀ p ∈ K, ∀ q ∈ K, g p q = f p q) : RedClique g K :=
  ⟨hK.1, fun p hp q hq hne => by rw [heq p hp q hq]; exact hK.2 p hp q hq hne⟩

/-- **dwie twarde krawędzie przeciwnych kolorów**: jeśli czerwona ab i niebieska xy są twarde w dobrym kolorowaniu,
    to ich jednoczesne przełożenie też tworzy czerwoną K_S lub niebieską K_T -/
theorem dwie_twarde (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (S T a b x y : Nat)
    (hgr : ¬ HasRed c V S) (hgb : ¬ HasBlue c V T)
    (hab : a ≠ b) (hxy : x ≠ y) (hred : c a b = true) (hblue : c x y = false)
    (h1 : HasBlue (flip c a b) V T) (h2 : HasRed (flip c x y) V S) :
    HasRed (flip (flip c a b) x y) V S ∨ HasBlue (flip (flip c a b) x y) V T := by
  obtain ⟨K, hKV, hKl, hKc⟩ := h1
  obtain ⟨L, hLV, hLl, hLc⟩ := h2
  have habK : a ∈ K ∧ b ∈ K := by
    apply Classical.byContradiction
    intro hn
    exact hgb ⟨K, hKV, hKl, blue_przenies _ _ K hKc (fun p hp q hq => (flip_poza c a b K hn p q hp hq).symm)⟩
  have hxyL : x ∈ L ∧ y ∈ L := by
    apply Classical.byContradiction
    intro hn
    exact hgr ⟨L, hLV, hLl, red_przenies _ _ L hLc (fun p hp q hq => (flip_poza c x y L hn p q hp hq).symm)⟩
  by_cases hK2 : x ∈ K ∧ y ∈ K
  · by_cases hL2 : a ∈ L ∧ b ∈ L
    · exfalso
      have key : ∀ p q, p ∈ K → q ∈ K → p ∈ L → q ∈ L → p ≠ q →
          ¬ ((p = a ∧ q = b) ∨ (p = b ∧ q = a)) → ¬ ((p = x ∧ q = y) ∨ (p = y ∧ q = x)) → False := by
        intro p q hpK hqK hpL hqL hpq n1 n2
        have e1 : flip c a b p q = false := hKc.2 p hpK q hqK hpq
        have e2 : flip c x y p q = true := hLc.2 p hpL q hqL hpq
        rw [flip_other n1] at e1
        rw [flip_other n2] at e2
        rw [e1] at e2
        exact Bool.false_ne_true e2
      by_cases hax : a = x
      · have hby : b ≠ y := by
          intro h
          subst hax; subst h
          rw [hred] at hblue; exact Bool.noConfusion hblue
        exact key b y habK.2 hK2.2 hL2.2 hxyL.2 hby (by omega) (by omega)
      · by_cases hay : a = y
        · have hbx : b ≠ x := by
            intro h
            rw [hay, h, hs y x] at hred
            rw [hred] at hblue; exact Bool.noConfusion hblue
          exact key b x habK.2 hK2.1 hL2.2 hxyL.1 hbx (by omega) (by omega)
        · by_cases hxb : x = b
          · exact key a y habK.1 hK2.2 hL2.1 hxyL.2 hay (by omega) (by omega)
          · exact key a x habK.1 hK2.1 hL2.1 hxyL.1 hax (by omega) (by omega)
    · left
      exact ⟨L, hLV, hLl, red_przenies (flip c x y) _ L hLc
        (fun p hp q hq => flip_cong _ _ x y p q (flip_poza c a b L hL2 p q hp hq))⟩
  · right
    exact ⟨K, hKV, hKl, blue_przenies (flip c a b) _ K hKc
      (fun p hp q hq => flip_poza (flip c a b) x y K hK2 p q hp hq)⟩

end RamseyCore
