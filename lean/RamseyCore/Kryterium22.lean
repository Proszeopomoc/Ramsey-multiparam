import RamseyCore.PelnaKrawedz

/-!
  Kryterium 22 (GPT, na podstawie pomysłu M. Machury i wyników tej pracy, 2.01.2027; formalizacja: Claude).
  Jeśli w każdym dobrym kolorowaniu na 42 wierzchołkach każdy zbiór 22 wierzchołków zawiera czerwoną czwórkę
  albo czerwony trójkąt pełny w CAŁYM kolorowaniu, to dobrego K43 nie ma, a więc R(5,5) ≤ 43.
  `Kryterium22` to zdanie OTWARTE: sprawdzone dla 656 znanych kolorowań, nie dla wszystkich. Lean 4 core.
-/
namespace RamseyCore

/-- w zbiorze S leży czerwony trójkąt, który ma w V czterech wspólnych czerwonych sąsiadów -/
def PelnyWZbiorze (red : Nat → Nat → Bool) (V S : List Nat) : Prop :=
  ∃ a ∈ S, ∃ b ∈ S, ∃ c ∈ S, a ≠ b ∧ a ≠ c ∧ b ≠ c ∧ red a b = true ∧ red a c = true ∧ red b c = true ∧
    ∃ W : List Nat, W.Nodup ∧ W.length = 4 ∧
      ∀ w ∈ W, w ∈ V ∧ w ≠ a ∧ w ≠ b ∧ w ≠ c ∧ red a w = true ∧ red b w = true ∧ red c w = true

def Kryterium22 : Prop :=
  ∀ red, Symm red → ∀ V : List Nat, V.Nodup → V.length = 42 → ¬ HasRed red V 5 → ¬ HasBlue red V 5 →
    ∀ S : List Nat, S.Nodup → (∀ x ∈ S, x ∈ V) → S.length = 22 → HasRed red S 4 ∨ PelnyWZbiorze red V S

/-- pełny trójkąt nie może leżeć w czerwonym sąsiedztwie wierzchołka spoza V (kolorowanie V ∪ {v} dobre) -/
theorem pelny_blokuje {red : Nat → Nat → Bool} (hs : Symm red) {Z V S : List Nat} {v : Nat} (hv : v ∈ Z) (hVZ : ∀ x ∈ V, x ∈ Z)
    (hvV : v ∉ V) (hr : ¬ HasRed red Z 5) (hb : ¬ HasBlue red Z 5) (hSV : ∀ x ∈ S, x ∈ V) (hS : ∀ x ∈ S, red v x = true) :
    ¬ PelnyWZbiorze red V S := by
  rintro ⟨a, ha, b, hb', c, hc, hab, hac, hbc, rab, rac, rbc, W, nW, lW, hW⟩
  have va : v ≠ a := fun e => hvV (e ▸ hSV a ha)
  have vb : v ≠ b := fun e => hvV (e ▸ hSV b hb')
  have vc : v ≠ c := fun e => hvV (e ▸ hSV c hc)
  -- każda czerwona krawędź xy we wspólnym sąsiedztwie trójkąta daje czerwoną piątkę
  have kl : ∀ x y, x ∈ Z → y ∈ Z → x ≠ y → x ≠ a → x ≠ b → x ≠ c → y ≠ a → y ≠ b → y ≠ c →
      red a x = true → red b x = true → red c x = true → red a y = true → red b y = true → red c y = true → red x y = false := by
    intro x y hx hy hxy xa xb xc ya yb yc ax bx cx ay by' cy
    apply Classical.byContradiction
    intro h
    have rxy : red x y = true := by simpa using h
    refine hr ⟨[a, b, c, x, y], ?_, rfl, ?_, ?_⟩
    · intro z hz
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hz
      rcases hz with e | e | e | e | e <;> subst e
      · exact hVZ _ (hSV _ ha)
      · exact hVZ _ (hSV _ hb')
      · exact hVZ _ (hSV _ hc)
      · exact hx
      · exact hy
    · simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, List.nodup_nil, and_true]
      exact ⟨⟨hab, hac, xa.symm, ya.symm⟩, ⟨hbc, xb.symm, yb.symm⟩, ⟨xc.symm, yc.symm⟩, hxy⟩
    · intro p hp q hq hpq
      have sy : ∀ i j, red i j = true → red j i = true := fun i j h => (hs j i).trans h
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hp hq
      rcases hp with e | e | e | e | e <;> rcases hq with f | f | f | f | f <;> subst e <;> subst f <;>
        first
          | exact absurd rfl hpq
          | assumption
          | (apply sy; assumption)
  refine hb ⟨v :: W, ?_, by simp [lW], ?_, ?_⟩
  · intro z hz
    rcases List.mem_cons.mp hz with e | e
    · exact e ▸ hv
    · exact hVZ _ (hW z e).1
  · exact List.nodup_cons.mpr ⟨fun h => hvV (hW v h).1, nW⟩
  · have vw : ∀ w ∈ W, red v w = false := by
      intro w hw
      obtain ⟨w1, w2, w3, w4, w5, w6, w7⟩ := hW w hw
      exact kl v w hv (hVZ _ w1) (fun e => hvV (e ▸ w1)) va vb vc w2 w3 w4
        ((hs a v).trans (hS a ha)) ((hs b v).trans (hS b hb')) ((hs c v).trans (hS c hc)) w5 w6 w7
    intro p hp q hq hpq
    rcases List.mem_cons.mp hp with e | e <;> rcases List.mem_cons.mp hq with f | f
    · exact absurd (e.trans f.symm) hpq
    · subst e; exact vw q f
    · subst f; exact (hs p q).trans (vw p e)
    · obtain ⟨w1, w2, w3, w4, w5, w6, w7⟩ := hW p e
      obtain ⟨u1, u2, u3, u4, u5, u6, u7⟩ := hW q f
      exact kl p q (hVZ _ w1) (hVZ _ u1) hpq w2 w3 w4 u2 u3 u4 w5 w6 w7 u5 u6 u7

/-- w dobrym K43 wierzchołek o czerwonym stopniu ≥ 22 przeczy Kryterium22 -/
theorem brak_stopnia_ge22 (K : Kryterium22) {red : Nat → Nat → Bool} (hs : Symm red) {Z : List Nat} (hZ : Z.Nodup) (hl : Z.length = 43)
    (hr : ¬ HasRed red Z 5) (hb : ¬ HasBlue red Z 5) {v : Nat} (hv : v ∈ Z) (hd : 22 ≤ (redNbhd red Z v).length) : False := by
  have mV : ∀ x ∈ Z.erase v, x ∈ Z := fun x hx => List.mem_of_mem_erase hx
  have nV : (Z.erase v).Nodup := hZ.erase v
  have vV : v ∉ Z.erase v := fun h => (List.Nodup.mem_erase_iff hZ).mp h |>.1 rfl
  have mS : ∀ x ∈ (redNbhd red Z v).take 22, x ∈ Z ∧ x ≠ v ∧ red v x = true := by
    intro x hx
    simpa using List.mem_filter.mp (List.mem_of_mem_take hx)
  have sV : ∀ x ∈ (redNbhd red Z v).take 22, x ∈ Z.erase v := fun x hx =>
    (List.Nodup.mem_erase_iff hZ).mpr ⟨(mS x hx).2.1, (mS x hx).1⟩
  have h := K red hs (Z.erase v) nV (by rw [List.length_erase_of_mem hv, hl])
    (fun ⟨S, a, b, c⟩ => hr ⟨S, fun x hx => mV x (a x hx), b, c⟩) (fun ⟨S, a, b, c⟩ => hb ⟨S, fun x hx => mV x (a x hx), b, c⟩)
    ((redNbhd red Z v).take 22) ((List.take_sublist _ _).nodup (hZ.filter _)) sV (by rw [List.length_take]; omega)
  rcases h with ⟨S, hS, lS, cS⟩ | h
  · refine hr (sklej_czerwone hs (S := [v]) (T := S) ⟨by simp, ?_⟩ cS ?_ ?_ (by simp [lS]) ?_)
    · intro a ha b hb' hab
      simp at ha hb'; exact absurd (ha.trans hb'.symm) hab
    · intro s hs' t ht
      simp at hs'; subst hs'; exact (mS t (hS t ht)).2.2
    · intro s hs' ht
      simp at hs'; subst hs'; exact (mS s (hS s ht)).2.1 rfl
    · intro x hx
      rcases List.mem_append.mp hx with h | h
      · simp at h; exact h ▸ hv
      · exact (mS x (hS x h)).1
  · exact pelny_blokuje hs hv mV vV hr hb sV (fun x hx => (mS x hx).2.2) h

/-- **Kryterium22 ⇒ R(5,5) ≤ 43** -/
theorem kryterium22_daje_43 (h45 : Ramsey 4 5 25) (K : Kryterium22) : Ramsey 5 5 43 := by
  intro red hs V hV hl
  apply Classical.byContradiction
  intro hno
  have nZ : (V.take 43).Nodup := (List.take_sublist _ _).nodup hV
  have lZ : (V.take 43).length = 43 := by rw [List.length_take]; omega
  have hr : ¬ HasRed red (V.take 43) 5 := fun ⟨S, a, b, c⟩ => hno (Or.inl ⟨S, fun x hx => List.mem_of_mem_take (a x hx), b, c⟩)
  have hb : ¬ HasBlue red (V.take 43) 5 := fun ⟨S, a, b, c⟩ => hno (Or.inr ⟨S, fun x hx => List.mem_of_mem_take (a x hx), b, c⟩)
  have hrc : ¬ HasRed (fun x y => !red x y) (V.take 43) 5 := fun h => hb (hasRed_compl h)
  have hbc : ¬ HasBlue (fun x y => !red x y) (V.take 43) 5 := fun h => hr (hasBlue_compl h)
  obtain ⟨w, hw, hp⟩ := istnieje_parzysty red hs _ nZ (by omega)
  obtain ⟨_, _, d3⟩ := stopnie43 h45 red hs _ nZ lZ hr hb w hw
  have e1 : (redNbhd red (V.take 43) w).length = ((V.take 43).filter (fun x => x != w && red w x)).length := rfl
  have e2 : (blueNbhd red (V.take 43) w).length = ((V.take 43).filter (fun x => x != w && !red w x)).length := rfl
  have hc : (redNbhd (fun x y => !red x y) (V.take 43) w).length = (blueNbhd red (V.take 43) w).length := by rw [redNbhd_compl]
  by_cases h : 22 ≤ (redNbhd red (V.take 43) w).length
  · exact brak_stopnia_ge22 K hs nZ lZ hr hb hw h
  · exact brak_stopnia_ge22 K (compl_symm hs) nZ lZ hrc hbc hw (by omega)

end RamseyCore
