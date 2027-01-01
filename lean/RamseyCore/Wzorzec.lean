/-!
  Wzorzec blokujący nowy wierzchołek (certyfikat częściowy: pomysł GPT na podstawie przemyśleń M. Machury i wyników tej pracy).
  Wzorzec = zbiór czwórek czerwonych `Cz` i niebieskich `Ni` dobrego kolorowania. Nowy wierzchołek to x : Nat → Bool (true = czerwona).
  Twierdzenie (Claude): jeśli jakiś wierzchołek v nie leży w żadnej niebieskiej (albo żadnej czerwonej) czwórce wzorca,
  to „bliźniak” v przechodzi przez wzorzec. Dlatego wzorzec blokujący musi obejmować KAŻDY wierzchołek w obu kolorach. Lean 4 core.
-/
namespace RamseyCore

/-- czwórka jednego koloru k -/
def Czw (col : Nat → Nat → Bool) (k : Bool) (a b c d : Nat) : Prop :=
  col a b = k ∧ col a c = k ∧ col a d = k ∧ col b c = k ∧ col b d = k ∧ col c d = k

/-- v razem z czwórką koloru k nie tworzy piątki koloru k -/
def BezPiatki (col : Nat → Nat → Bool) (k : Bool) : Prop :=
  ∀ v a b c d, v ≠ a → v ≠ b → v ≠ c → v ≠ d → Czw col k a b c d →
    ¬ (col v a = k ∧ col v b = k ∧ col v c = k ∧ col v d = k)

/-- x nie tworzy piątki z żadną czwórką wzorca P koloru k -/
def Przechodzi (P : Nat → Nat → Nat → Nat → Prop) (k : Bool) (x : Nat → Bool) : Prop :=
  ∀ a b c d, P a b c d → ¬ (x a = k ∧ x b = k ∧ x c = k ∧ x d = k)

/-- Bliźniak: v nie leży w żadnej czwórce koloru k z wzorca P, a krawędź nowy–v dostaje kolor k. -/
theorem blizniak (col : Nat → Nat → Bool) (k : Bool) (P Q : Nat → Nat → Nat → Nat → Prop)
    (hk : BezPiatki col k) (hn : BezPiatki col (!k))
    (hP : ∀ a b c d, P a b c d → Czw col k a b c d) (hQ : ∀ a b c d, Q a b c d → Czw col (!k) a b c d)
    (v : Nat) (hv : ∀ a b c d, P a b c d → v ≠ a ∧ v ≠ b ∧ v ≠ c ∧ v ≠ d) :
    ∃ x : Nat → Bool, Przechodzi P k x ∧ Przechodzi Q (!k) x := by
  refine ⟨fun w => if w = v then k else col v w, ?_, ?_⟩
  · intro a b c d h ⟨xa, xb, xc, xd⟩
    obtain ⟨na, nb, nc, nd⟩ := hv a b c d h
    simp only [ite_eq_right (Ne.symm na), ite_eq_right (Ne.symm nb), ite_eq_right (Ne.symm nc), ite_eq_right (Ne.symm nd)] at xa xb xc xd
    exact hk v a b c d na nb nc nd (hP a b c d h) ⟨xa, xb, xc, xd⟩
  · intro a b c d h ⟨xa, xb, xc, xd⟩
    have sp : ∀ w, (if w = v then k else col v w) = (!k) → v ≠ w ∧ col v w = (!k) := by
      intro w hw
      by_cases e : w = v
      · rw [ite_eq_left e] at hw; cases k <;> simp at hw
      · rw [ite_eq_right e] at hw; exact ⟨Ne.symm e, hw⟩
    obtain ⟨na, ya⟩ := sp a xa; obtain ⟨nb, yb⟩ := sp b xb
    obtain ⟨nc, yc⟩ := sp c xc; obtain ⟨nd, yd⟩ := sp d xd
    exact hn v a b c d na nb nc nd (hQ a b c d h) ⟨ya, yb, yc, yd⟩

/-- Wzorzec blokujący (żadne x nie przechodzi) zawiera przy każdym v czwórkę koloru k; z symetrii także koloru !k. -/
theorem wzorzec_obejmuje (col : Nat → Nat → Bool) (k : Bool) (P Q : Nat → Nat → Nat → Nat → Prop)
    (hk : BezPiatki col k) (hn : BezPiatki col (!k))
    (hP : ∀ a b c d, P a b c d → Czw col k a b c d) (hQ : ∀ a b c d, Q a b c d → Czw col (!k) a b c d)
    (blok : ¬ ∃ x : Nat → Bool, Przechodzi P k x ∧ Przechodzi Q (!k) x) (v : Nat) :
    ∃ a b c d, P a b c d ∧ (v = a ∨ v = b ∨ v = c ∨ v = d) := by
  apply Classical.byContradiction
  intro h
  apply blok
  apply blizniak col k P Q hk hn hP hQ v
  intro a b c d hp
  refine ⟨fun e => h ⟨a, b, c, d, hp, ?_⟩, fun e => h ⟨a, b, c, d, hp, ?_⟩,
          fun e => h ⟨a, b, c, d, hp, ?_⟩, fun e => h ⟨a, b, c, d, hp, ?_⟩⟩ <;> simp [e]

end RamseyCore
