import RamseyCore.Witnesses

/-!
  Zamrożenie (Claude, 28.12.2026), Lean 4 core. Most między liczbami Ramseya a fizyką problemów spełnialności:
  pojęcia „zmienna zamrożona” i „rozwiązanie izolowane” (Zdeborová–Mézard, PRL 2008, arXiv:0803.2955),
  zapisane dla kolorowań krawędzi. Opis i pomiary: research/claude/skupiska/ (gałąź claude/krzywa-przezycia).

  * `flip c u v`: kolorowanie c z odwróconym kolorem krawędzi {u, v};
  * krawędź jest **zamrożona**, gdy jej odwrócenie tworzy zakazaną klikę;
  * kolorowanie jest **izolowane**, gdy zamrożone są wszystkie krawędzie.

  Twierdzenia: graf Paleya P17 (jedyny (4,4)-graf na 17 wierzchołkach) i cyrkulant C13(1,5)
  (jedyny (3,5)-graf na 13 wierzchołkach) są rozwiązaniami izolowanymi. Sprawdza jądro (`decide +kernel`).
-/

namespace RamseyCore

/-- odwrócenie koloru jednej krawędzi {u, v} -/
def flip (c : Nat → Nat → Bool) (u v : Nat) (x y : Nat) : Bool :=
  if (x = u ∧ y = v) ∨ (x = v ∧ y = u) then !c x y else c x y

/-- czy jest klika rozmiaru 3 / 4 / 5 (sprawdzarki istnienia) -/
def has3 (c : Nat → Nat → Bool) (n : Nat) : Bool := !chk3 c n
def has4 (c : Nat → Nat → Bool) (n : Nat) : Bool := !chk4 c n
def has5 (c : Nat → Nat → Bool) (n : Nat) : Bool := !chk5 c n

/-- krawędź {u, v} zamrożona w (s,t)-kolorowaniu: po odwróceniu pojawia się czerwona K_s lub niebieska K_t -/
def Frozen (s t n : Nat) (c : Nat → Nat → Bool) (u v : Nat) : Prop :=
  (s = 3 ∧ ¬ noClique3 (flip c u v) n ∨ s = 4 ∧ ¬ noClique4 (flip c u v) n) ∨
  (t = 4 ∧ ¬ noClique4 (blue (flip c u v)) n ∨ t = 5 ∧ ¬ noClique5 (blue (flip c u v)) n)

/-- rozwiązanie izolowane: każda krawędź jest zamrożona -/
def Isolated (s t n : Nat) (c : Nat → Nat → Bool) : Prop :=
  ∀ u, u < n → ∀ v, v < u → Frozen s t n c u v

theorem not_no3 {c : Nat → Nat → Bool} {n : Nat} (h : has3 c n = true) : ¬ noClique3 c n := by
  intro h'
  have : chk3 c n = true := by
    simp only [chk3, List.all_eq_true, List.mem_range]
    intro a ha b hb d hd
    cases hx : (c a b && c a d && c b d)
    · rfl
    · simp only [Bool.and_eq_true] at hx
      obtain ⟨⟨h1, h2⟩, h3⟩ := hx
      exact (h' a ha b hb d hd ⟨h1, h2, h3⟩).elim
  simp [has3, this] at h

theorem not_no4 {c : Nat → Nat → Bool} {n : Nat} (h : has4 c n = true) : ¬ noClique4 c n := by
  intro h'
  have : chk4 c n = true := by
    simp only [chk4, List.all_eq_true, List.mem_range]
    intro a ha b hb d hd e he
    cases hx : (c a b && c a d && c a e && c b d && c b e && c d e)
    · rfl
    · simp only [Bool.and_eq_true] at hx
      obtain ⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩ := hx
      exact (h' a ha b hb d hd e he ⟨h1, h2, h3, h4, h5, h6⟩).elim
  simp [has4, this] at h

theorem not_no5 {c : Nat → Nat → Bool} {n : Nat} (h : has5 c n = true) : ¬ noClique5 c n := by
  intro h'
  have : chk5 c n = true := by
    simp only [chk5, List.all_eq_true, List.mem_range]
    intro a ha b hb d hd e he f hf
    cases hx : (c a b && c a d && c a e && c a f && c b d && c b e && c b f && c d e && c d f && c e f)
    · rfl
    · simp only [Bool.and_eq_true] at hx
      obtain ⟨⟨⟨⟨⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩, h7⟩, h8⟩, h9⟩, h10⟩ := hx
      exact (h' a ha b hb d hd e he f hf ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩).elim
  simp [has5, this] at h

/-- sprawdzarka izolacji dla (4,4): każde odwrócenie daje czerwoną lub niebieską K4 -/
def isolated44 (c : Nat → Nat → Bool) (n : Nat) : Bool :=
  (List.range n).all fun u => (List.range u).all fun v =>
    has4 (flip c u v) n || has4 (blue (flip c u v)) n

/-- sprawdzarka izolacji dla (3,5) -/
def isolated35 (c : Nat → Nat → Bool) (n : Nat) : Bool :=
  (List.range n).all fun u => (List.range u).all fun v =>
    has3 (flip c u v) n || has5 (blue (flip c u v)) n

theorem isolated44_sound (c : Nat → Nat → Bool) (n : Nat) (h : isolated44 c n = true) :
    Isolated 4 4 n c := by
  intro u hu v hv
  simp only [isolated44, List.all_eq_true, List.mem_range, Bool.or_eq_true] at h
  rcases h u hu v hv with h | h
  · exact Or.inl (Or.inr ⟨rfl, not_no4 h⟩)
  · exact Or.inr (Or.inl ⟨rfl, not_no4 h⟩)

theorem isolated35_sound (c : Nat → Nat → Bool) (n : Nat) (h : isolated35 c n = true) :
    Isolated 3 5 n c := by
  intro u hu v hv
  simp only [isolated35, List.all_eq_true, List.mem_range, Bool.or_eq_true] at h
  rcases h u hu v hv with h | h
  · exact Or.inl (Or.inl ⟨rfl, not_no3 h⟩)
  · exact Or.inr (Or.inr ⟨rfl, not_no5 h⟩)

/-- C13(1,5), jedyny (3,5)-graf na 13 wierzchołkach, jest rozwiązaniem izolowanym -/
theorem c13_isolated : Isolated 3 5 13 c13 :=
  isolated35_sound c13 13 (by decide +kernel)

/-- graf Paleya P17, jedyny (4,4)-graf na 17 wierzchołkach, jest rozwiązaniem izolowanym -/
theorem p17_isolated : Isolated 4 4 17 p17 :=
  isolated44_sound p17 17 (by decide +kernel)

end RamseyCore
