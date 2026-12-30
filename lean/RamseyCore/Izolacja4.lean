import RamseyCore.Krawedzie114

/-!
  Zerowy ładunek ⇒ każde inne dobre kolorowanie brzegowe różni się na co najmniej 4 krawędziach (Claude, 30.12.2026).
  Domknięcie łańcucha z `Odleglosc4.lean`: tam L2 = 0 było w języku przełożeń, a parzystość w języku liczby
  różniących się par. Tu: jeśli dwa dobre kolorowania różnią się dokładnie na 2 krawędziach, to drugie jest podwójnym
  przełożeniem pierwszego (`zmiana_flip`: przełożenie jednej różniącej się krawędzi zmniejsza liczbę różnic o 2),
  co wyklucza `zero_charge_L2`. Razem z parzystością (`zero_charge_parzysta`):

  `zero_charge_izolacja`: D(c,d) = 0 ∨ D(c,d) ≥ 8, gdzie D = liczba różniących się par uporządkowanych
  (czyli: identyczne albo różne na ≥ 4 krawędziach).
-/

namespace RamseyCore

theorem sumTo_nonneg (n : Nat) (f : Nat → Int) (h : ∀ i, i < n → 0 ≤ f i) : 0 ≤ sumTo n f := by
  have := sumTo_le n (fun _ => 0) f h
  rw [sumTo_zero] at this
  exact this

theorem sumTo_sub (n : Nat) (f g : Nat → Int) : sumTo n (fun i => f i - g i) = sumTo n f - sumTo n g := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih => simp only [sumTo, ih]; omega

theorem sumTo_terms_zero (n : Nat) : ∀ (f : Nat → Int), (∀ i, i < n → 0 ≤ f i) → sumTo n f = 0 →
    ∀ i, i < n → f i = 0 := by
  induction n with
  | zero => intro f _ _ i hi; omega
  | succ n ih =>
    intro f h hz i hi
    simp only [sumTo] at hz
    have h1 := sumTo_nonneg n f (fun i hi => h i (by omega))
    have h2 := h n (by omega)
    by_cases hin : i = n
    · subst hin; omega
    · exact ih f (fun i hi => h i (by omega)) (by omega) i (by omega)

theorem sumTo_pos_term (n : Nat) (f : Nat → Int) (h : ∀ i, i < n → 0 ≤ f i) (hp : 0 < sumTo n f) :
    ∃ i, i < n ∧ 0 < f i := by
  apply Classical.byContradiction
  intro hno
  have hz : ∀ i, i < n → f i = 0 := fun i hi => by
    have := h i hi
    have : ¬ 0 < f i := fun hh => hno ⟨i, hi, hh⟩
    omega
  have : sumTo n f = sumTo n (fun _ => 0) := sumTo_ext n _ _ hz
  rw [this, sumTo_zero] at hp
  omega

theorem zmiana_nonneg (c d : Nat → Nat → Bool) (p q : Nat) : 0 ≤ zmiana c d p q := by
  unfold zmiana; split <;> omega

theorem zmiana_le1 (c d : Nat → Nat → Bool) (p q : Nat) : zmiana c d p q ≤ 1 := by
  unfold zmiana; split <;> omega

theorem zmiana_pos (c d : Nat → Nat → Bool) (p q : Nat) (h : 0 < zmiana c d p q) : p ≠ q ∧ c p q ≠ d p q := by
  unfold zmiana at h
  split at h
  · assumption
  · omega

theorem zmiana_zero (c d : Nat → Nat → Bool) (p q : Nat) (h : zmiana c d p q = 0) (hpq : p ≠ q) : c p q = d p q := by
  unfold zmiana at h
  apply Classical.byContradiction
  intro hne
  rw [if_pos ⟨hpq, hne⟩] at h
  omega

def pairInd (u v p q : Nat) : Int := if (p = u ∧ q = v) ∨ (p = v ∧ q = u) then 1 else 0

theorem zmiana_flip (c d : Nat → Nat → Bool) (hc : Symm c) (hd : Symm d) (u v : Nat) (huv : u ≠ v)
    (hdiff : c u v ≠ d u v) (p q : Nat) :
    zmiana (flip c u v) d p q = zmiana c d p q - pairInd u v p q := by
  unfold zmiana pairInd
  by_cases hpq : (p = u ∧ q = v) ∨ (p = v ∧ q = u)
  · have hfl : flip c u v p q = !c p q := by unfold flip; rw [if_pos hpq]
    have hne : p ≠ q := by omega
    have hcd : c p q ≠ d p q := by
      rcases hpq with ⟨h1, h2⟩ | ⟨h1, h2⟩
      · rw [h1, h2]; exact hdiff
      · rw [h1, h2, hc v u, hd v u]; exact hdiff
    have hd' : d p q = !c p q := by
      cases h1 : c p q <;> cases h2 : d p q <;> simp_all
    have hn1 : ¬ (p ≠ q ∧ (!c p q) ≠ d p q) := fun h => h.2 (by rw [hd'])
    rw [hfl, if_pos hpq, if_neg hn1, if_pos ⟨hne, hcd⟩]
    all_goals omega
  · rw [flip_other hpq, if_neg hpq, Int.sub_zero]

theorem jeden_punkt (n v : Nat) : sumTo n (fun q => if q = v then (1 : Int) else 0) = if v < n then 1 else 0 := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih =>
    simp only [sumTo, ih]
    by_cases h1 : v < n
    · have h3 : ¬ n = v := by omega
      have h2 : v < n + 1 := by omega
      simp [h1, h3, h2]
    · by_cases h3 : n = v
      · subst h3; simp
      · have h2 : ¬ v < n + 1 := by omega
        simp [h1, h3, h2]

theorem pairInd_suma (n u v : Nat) (hu : u < n) (hv : v < n) (huv : u ≠ v) :
    sumTo n (fun p => sumTo n (fun q => pairInd u v p q)) = 2 := by
  have inner : ∀ p, sumTo n (fun q => pairInd u v p q)
      = (if p = u then (1 : Int) else 0) + (if p = v then (1 : Int) else 0) := by
    intro p
    have e : sumTo n (fun q => pairInd u v p q)
        = sumTo n (fun q => (if p = u then (1 : Int) else 0) * (if q = v then (1 : Int) else 0)
            + (if p = v then (1 : Int) else 0) * (if q = u then (1 : Int) else 0)) := by
      apply sumTo_ext
      intro q _
      unfold pairInd
      by_cases a1 : p = u <;> by_cases a2 : q = v <;> by_cases a3 : p = v <;> by_cases a4 : q = u <;>
        simp [a1, a2, a3, a4, huv, Ne.symm huv] <;> omega
    rw [e, lin2, jeden_punkt, jeden_punkt, if_pos hv, if_pos hu, Int.mul_one, Int.mul_one]
  rw [sumTo_ext n _ _ (fun p _ => inner p), sumTo_add, jeden_punkt, jeden_punkt, if_pos hu, if_pos hv]
  all_goals omega

theorem red_zgodne (f g : Nat → Nat → Bool) (V : List Nat) (k : Nat)
    (h : ∀ p q, p ∈ V → q ∈ V → p ≠ q → f p q = g p q) : HasRed f V k → HasRed g V k := by
  intro ⟨K, hKV, hKl, hKnd, hKc⟩
  exact ⟨K, hKV, hKl, hKnd, fun p hp q hq hpq => by rw [← h p q (hKV p hp) (hKV q hq) hpq]; exact hKc p hp q hq hpq⟩

theorem blue_zgodne (f g : Nat → Nat → Bool) (V : List Nat) (k : Nat)
    (h : ∀ p q, p ∈ V → q ∈ V → p ≠ q → f p q = g p q) : HasBlue f V k → HasBlue g V k := by
  intro ⟨K, hKV, hKl, hKnd, hKc⟩
  exact ⟨K, hKV, hKl, hKnd, fun p hp q hq hpq => by rw [← h p q (hKV p hp) (hKV q hq) hpq]; exact hKc p hp q hq hpq⟩

/-- przełożenie różniącej się krawędzi zmniejsza liczbę różniących się par uporządkowanych o 2 -/
theorem roznica_flip (n : Nat) (c d : Nat → Nat → Bool) (hc : Symm c) (hd : Symm d) (u v : Nat)
    (hu : u < n) (hv : v < n) (huv : u ≠ v) (hdiff : c u v ≠ d u v) :
    sumTo n (fun p => sumTo n (fun q => zmiana (flip c u v) d p q))
      = sumTo n (fun p => sumTo n (fun q => zmiana c d p q)) - 2 := by
  have e : sumTo n (fun p => sumTo n (fun q => zmiana (flip c u v) d p q))
      = sumTo n (fun p => sumTo n (fun q => zmiana c d p q) - sumTo n (fun q => pairInd u v p q)) := by
    apply sumTo_ext
    intro p _
    rw [← sumTo_sub]
    exact sumTo_ext n _ _ (fun q _ => zmiana_flip c d hc hd u v huv hdiff p q)
  rw [e, sumTo_sub, pairInd_suma n u v hu hv huv]

/-- **izolacja przy zerowym ładunku**: dwa dobre kolorowania brzegowe na {0,…,n−1} są równe albo różnią się
    na co najmniej 4 krawędziach (≥ 8 par uporządkowanych) -/
theorem zero_charge_izolacja (s t a b : Nat) (ha1 : 1 ≤ a) (hb1 : 1 ≤ b)
    (ha : Ramsey s (t + 1) a) (hb : Ramsey (s + 1) t b)
    (n : Nat) (hn : n = a + b - 1) (c d : Nat → Nat → Bool) (hc : Symm c) (hd : Symm d)
    (hrc : ¬ HasRed c (List.range n) (s + 1)) (hbc : ¬ HasBlue c (List.range n) (t + 1))
    (hrd : ¬ HasRed d (List.range n) (s + 1)) (hbd : ¬ HasBlue d (List.range n) (t + 1)) :
    sumTo n (fun p => sumTo n (fun q => zmiana c d p q)) = 0 ∨
      8 ≤ sumTo n (fun p => sumTo n (fun q => zmiana c d p q)) := by
  obtain ⟨k, hk⟩ := zero_charge_parzysta s t a b ha1 hb1 ha hb n hn c d hc hd hrc hbc hrd hbd
  have hnn : ∀ (e : Nat → Nat → Bool) p, p < n → 0 ≤ sumTo n (fun q => zmiana e d p q) :=
    fun e p _ => sumTo_nonneg n _ (fun q _ => zmiana_nonneg e d p q)
  have hD0 := sumTo_nonneg n _ (fun p hp => hnn c p hp)
  by_cases h0 : sumTo n (fun p => sumTo n (fun q => zmiana c d p q)) = 0
  · exact Or.inl h0
  right
  apply Classical.byContradiction
  intro hlt
  have h4 : sumTo n (fun p => sumTo n (fun q => zmiana c d p q)) = 4 := by omega
  -- pierwsza różniąca się krawędź
  obtain ⟨u, hu, hpu⟩ := sumTo_pos_term n _ (fun p hp => hnn c p hp) (by omega)
  obtain ⟨v, hv, hpv⟩ := sumTo_pos_term n _ (fun q _ => zmiana_nonneg c d u q) hpu
  obtain ⟨huv, hdiff⟩ := zmiana_pos c d u v hpv
  have hc1 : Symm (flip c u v) := flip_symm hc u v
  have h2 := roznica_flip n c d hc hd u v hu hv huv hdiff
  rw [h4] at h2
  -- druga różniąca się krawędź
  obtain ⟨x, hx, hpx⟩ := sumTo_pos_term n _ (fun p hp => hnn (flip c u v) p hp) (by omega)
  obtain ⟨y, hy, hpy⟩ := sumTo_pos_term n _ (fun q _ => zmiana_nonneg (flip c u v) d x q) hpx
  have hpy' : 0 < zmiana (flip c u v) d x y := hpy
  obtain ⟨hxy, hdiff2⟩ := zmiana_pos (flip c u v) d x y hpy'
  have hne : ¬ ((x = u ∧ y = v) ∨ (x = v ∧ y = u)) := by
    intro hh
    have e := zmiana_flip c d hc hd u v huv hdiff x y
    have hp1 : pairInd u v x y = 1 := by unfold pairInd; rw [if_pos hh]
    have := zmiana_le1 c d x y
    omega
  have h3 := roznica_flip n (flip c u v) d hc1 hd x y hx hy hxy hdiff2
  rw [h2] at h3
  -- po dwóch przełożeniach zgodność z d na wszystkich parach
  have hzero := sumTo_terms_zero n _ (fun p hp => hnn (flip (flip c u v) x y) p hp) (by omega)
  have hagree : ∀ p q, p ∈ List.range n → q ∈ List.range n → p ≠ q → flip (flip c u v) x y p q = d p q := by
    intro p q hp hq hpq
    have hpn := List.mem_range.mp hp
    have hqn := List.mem_range.mp hq
    have hrow := sumTo_terms_zero n _ (fun q _ => zmiana_nonneg (flip (flip c u v) x y) d p q) (hzero p hpn) q hqn
    exact zmiana_zero _ d p q hrow hpq
  have hlen : (List.range n).length = a + b - 1 := by simp [hn]
  have hL2 := zero_charge_L2 s t a b ha1 hb1 ha hb c hc (List.range n) (List.nodup_range ..) hlen hrc hbc
    u v x y (List.mem_range.mpr hu) (List.mem_range.mpr hv) (List.mem_range.mpr hx) (List.mem_range.mpr hy) huv hxy hne
  rcases hL2 with hR | hB
  · exact hrd (red_zgodne _ d _ _ hagree hR)
  · exact hbd (blue_zgodne _ d _ _ hagree hB)

end RamseyCore
