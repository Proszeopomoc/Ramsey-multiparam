import RamseyCore.Goodman

/-!
  Parzystość odległości między kolorowaniami o tych samych stopniach (Claude, 30.12.2026), Lean 4 core.
  Obserwacja M. Machury (parzyste/nieparzyste zmiany; „eskalacja”): w kryształach każda znaleziona przebudowa
  zmienia parzystą liczbę krawędzi (4, 8, …); pomiar: `research/claude/luz/eskalacja.c`, przebieg Actions 52631254663.

  Twierdzenie `odleglosc_parzysta`: jeśli dwa symetryczne 2-kolorowania c, d zbioru {0,…,n−1} mają w każdym wierzchołku
  ten sam stopień czerwony, to liczba uporządkowanych par (a,b), na których się różnią, jest podzielna przez 4,
  czyli liczba różniących się krawędzi jest PARZYSTA. Dowód: w każdym wierzchołku tyle samo krawędzi traci kolor czerwony,
  ile go zyskuje; suma strat po wierzchołkach liczy każdą krawędź dwa razy (`sym_even`).

  Wniosek (komentarz, łańcuch z innymi modułami): przy zerowym ładunku wszystkie dobre kolorowania na R−1 wierzchołkach
  są regularne o tym samym stopniu (okno stopni z `Recursion.lean` jest jednym punktem), więc dwa takie kolorowania
  różnią się na parzystej liczbie krawędzi; odległość 1 wyklucza zamrożenie (`ZeroLadunek.lean`), a odległość 2 —
  `DwieTwarde.lean`; zatem odległość ≥ 4.
-/

namespace RamseyCore

/-- suma symetrycznej funkcji z zerami na przekątnej po wszystkich parach uporządkowanych jest parzysta -/
theorem sym_even (n : Nat) (f : Nat → Nat → Int) (hs : ∀ a b, f a b = f b a) (hd : ∀ a, f a a = 0) :
    ∃ k, sumTo n (fun a => sumTo n (fun b => f a b)) = 2 * k := by
  induction n with
  | zero => exact ⟨0, by simp [sumTo]⟩
  | succ n ih =>
    obtain ⟨k, hk⟩ := ih
    refine ⟨k + sumTo n (fun b => f n b), ?_⟩
    simp only [sumTo]
    rw [sumTo_add, hk, hd n]
    have h : sumTo n (fun a => f a n) = sumTo n (fun b => f n b) := sumTo_ext n _ _ (fun i _ => hs i n)
    rw [h]
    omega

/-- krawędź traci czerwień: czerwona w c, niebieska w d -/
def strata (c d : Nat → Nat → Bool) (a b : Nat) : Int :=
  if a ≠ b ∧ c a b = true ∧ d a b = false then 1 else 0

/-- krawędź zyskuje czerwień: niebieska w c, czerwona w d -/
def zysk (c d : Nat → Nat → Bool) (a b : Nat) : Int :=
  if a ≠ b ∧ c a b = false ∧ d a b = true then 1 else 0

/-- krawędź różni się w c i d -/
def zmiana (c d : Nat → Nat → Bool) (a b : Nat) : Int :=
  if a ≠ b ∧ c a b ≠ d a b then 1 else 0

theorem zmiana_rozklad (c d : Nat → Nat → Bool) (a b : Nat) :
    zmiana c d a b = strata c d a b + zysk c d a b := by
  unfold zmiana strata zysk
  by_cases hab : a = b
  · simp [hab]
  · cases hc : c a b <;> cases hd : d a b <;> simp [hab]

theorem stopien_bilans (c d : Nat → Nat → Bool) (a b : Nat) :
    (if (a != b && c a b) = true then (1 : Int) else 0) + zysk c d a b
      = (if (a != b && d a b) = true then (1 : Int) else 0) + strata c d a b := by
  unfold strata zysk
  by_cases hab : a = b
  · simp [hab]
  · cases hc : c a b <;> cases hd : d a b <;> simp [hab]

theorem strata_symm (c d : Nat → Nat → Bool) (hc : Symm c) (hd : Symm d) (a b : Nat) :
    strata c d a b = strata c d b a := by
  unfold strata
  by_cases h : (a ≠ b ∧ c a b = true ∧ d a b = false)
  · have h2 : (b ≠ a ∧ c b a = true ∧ d b a = false) :=
      ⟨fun e => h.1 e.symm, (hc b a).trans h.2.1, (hd b a).trans h.2.2⟩
    rw [if_pos h, if_pos h2]
  · have h2 : ¬ (b ≠ a ∧ c b a = true ∧ d b a = false) :=
      fun h2 => h ⟨fun e => h2.1 e.symm, (hc a b).trans h2.2.1, (hd a b).trans h2.2.2⟩
    rw [if_neg h, if_neg h2]

theorem strata_diag (c d : Nat → Nat → Bool) (a : Nat) : strata c d a a = 0 := by
  unfold strata
  exact if_neg (fun h => h.1 rfl)

/-- **parzystość**: kolorowania o tych samych stopniach czerwonych różnią się na parzystej liczbie krawędzi
    (liczba różniących się par uporządkowanych = 4k) -/
theorem odleglosc_parzysta (n : Nat) (c d : Nat → Nat → Bool) (hc : Symm c) (hd : Symm d)
    (hdeg : ∀ a, a < n → rdegN c n a = rdegN d n a) :
    ∃ k, sumTo n (fun a => sumTo n (fun b => zmiana c d a b)) = 4 * k := by
  have hSZ : ∀ a, a < n → sumTo n (fun b => strata c d a b) = sumTo n (fun b => zysk c d a b) := by
    intro a ha
    have h1 : rdegN c n a + sumTo n (fun b => zysk c d a b) = rdegN d n a + sumTo n (fun b => strata c d a b) := by
      unfold rdegN
      rw [← sumTo_add, ← sumTo_add]
      exact sumTo_ext n _ _ (fun b _ => stopien_bilans c d a b)
    rw [hdeg a ha] at h1
    omega
  obtain ⟨k, hk⟩ := sym_even n (strata c d) (strata_symm c d hc hd) (strata_diag c d)
  refine ⟨k, ?_⟩
  have e1 : sumTo n (fun a => sumTo n (fun b => zmiana c d a b))
      = sumTo n (fun a => 2 * sumTo n (fun b => strata c d a b)) := by
    apply sumTo_ext
    intro a ha
    have : sumTo n (fun b => zmiana c d a b)
        = sumTo n (fun b => strata c d a b) + sumTo n (fun b => zysk c d a b) := by
      rw [← sumTo_add]; exact sumTo_ext n _ _ (fun b _ => zmiana_rozklad c d a b)
    rw [this, ← hSZ a ha]
    omega
  rw [e1, sumTo_smul, hk]
  omega

end RamseyCore
