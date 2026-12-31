import RamseyCore.Redukcja43

/-!
  Świadkowie twardości (kroki 2–4 z notatek M. Machury, opracowanie GPT, sprawdzone i sformalizowane przez Claude, 31.12.2026).
  Lean 4 core.

  Układ: dobre kolorowanie bez jednobarwnej K5, wierzchołek v, A = czerwone sąsiedztwo v, B = niebieskie sąsiedztwo v.
  * `swiadek_istnieje` (krok 2): jeśli v ma w K42 czerwony stopień 24, to każdy x ∈ B jest czerwono połączony z pewnym
    czerwonym trójkątem T ⊆ A („świadek twardości” krawędzi vx; z `twarda_niebieska_przy_pelnym_czerwonym`).
  * `wspolny_czerwony` (krok 3): dwa wierzchołki czerwono połączone z tym samym czerwonym trójkątem mają między sobą krawędź niebieską.
  * `pojemnosc_trojkata` (krok 3): żaden czerwony trójkąt nie jest świadkiem dla czterech wierzchołków B (P(T) ≤ 3).
  * `wspolny_niebieski` i `sprzecznosc_pary` (krok 4): dwa wierzchołki niebiesko połączone z tym samym niebieskim trójkątem
    mają krawędź czerwoną; więc żadna para nie ma jednocześnie wspólnego świadka czerwonego i wspólnego niebieskiego.
-/

namespace RamseyCore

/-- `x` jest czerwono połączony z każdym wierzchołkiem `T` (i nie leży w `T`) -/
def CzerwonoDo (red : Nat → Nat → Bool) (x : Nat) (T : List Nat) : Prop := x ∉ T ∧ ∀ y ∈ T, red x y = true

/-- `x` jest niebiesko połączony z każdym wierzchołkiem `T` (i nie leży w `T`) -/
def NiebieskoDo (red : Nat → Nat → Bool) (x : Nat) (T : List Nat) : Prop := x ∉ T ∧ ∀ y ∈ T, red x y = false

/-- krok 3: wspólny czerwony trójkąt ⇒ krawędź niebieska -/
theorem wspolny_czerwony {red : Nat → Nat → Bool} (hs : Symm red) {V T : List Nat} (hr : ¬ HasRed red V 5)
    (hT : RedClique red T) (hTl : T.length = 3) (hTV : ∀ y ∈ T, y ∈ V)
    {x y : Nat} (hx : x ∈ V) (hy : y ∈ V) (hxy : x ≠ y) (cx : CzerwonoDo red x T) (cy : CzerwonoDo red y T) :
    red x y = false := by
  cases h : red x y
  · rfl
  · exfalso
    apply hr
    refine ⟨x :: y :: T, ?_, by simp [hTl], ?_, ?_⟩
    · intro z hz; simp at hz; rcases hz with rfl | rfl | hz
      · exact hx
      · exact hy
      · exact hTV z hz
    · simp only [List.nodup_cons, List.mem_cons, not_or]
      exact ⟨⟨hxy, cx.1⟩, cy.1, hT.1⟩
    · intro a ha b hb hab
      simp only [List.mem_cons] at ha hb
      rcases ha with rfl | rfl | ha <;> rcases hb with rfl | rfl | hb
      · exact absurd rfl hab
      · exact h
      · exact cx.2 b hb
      · rw [hs]; exact h
      · exact absurd rfl hab
      · exact cy.2 b hb
      · rw [hs]; exact cx.2 a ha
      · rw [hs]; exact cy.2 a ha
      · exact hT.2 a ha b hb hab

/-- krok 4: wspólny niebieski trójkąt ⇒ krawędź czerwona -/
theorem wspolny_niebieski {red : Nat → Nat → Bool} (hs : Symm red) {V U : List Nat} (hb : ¬ HasBlue red V 5)
    (hU : BlueClique red U) (hUl : U.length = 3) (hUV : ∀ y ∈ U, y ∈ V)
    {x y : Nat} (hx : x ∈ V) (hy : y ∈ V) (hxy : x ≠ y) (cx : NiebieskoDo red x U) (cy : NiebieskoDo red y U) :
    red x y = true := by
  cases h : red x y
  · exfalso
    apply hb
    refine ⟨x :: y :: U, ?_, by simp [hUl], ?_, ?_⟩
    · intro z hz; simp at hz; rcases hz with rfl | rfl | hz
      · exact hx
      · exact hy
      · exact hUV z hz
    · simp only [List.nodup_cons, List.mem_cons, not_or]
      exact ⟨⟨hxy, cx.1⟩, cy.1, hU.1⟩
    · intro a ha b hb' hab
      simp only [List.mem_cons] at ha hb'
      rcases ha with rfl | rfl | ha <;> rcases hb' with rfl | rfl | hb'
      · exact absurd rfl hab
      · exact h
      · exact cx.2 b hb'
      · rw [hs]; exact h
      · exact absurd rfl hab
      · exact cy.2 b hb'
      · rw [hs]; exact cx.2 a ha
      · rw [hs]; exact cy.2 a ha
      · exact hU.2 a ha b hb' hab
  · rfl

/-- krok 4: para nie może mieć jednocześnie wspólnego czerwonego trójkąta (widzianego na czerwono)
    i wspólnego niebieskiego trójkąta (widzianego na niebiesko) -/
theorem sprzecznosc_pary {red : Nat → Nat → Bool} (hs : Symm red) {V T U : List Nat}
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5)
    (hT : RedClique red T) (hTl : T.length = 3) (hTV : ∀ y ∈ T, y ∈ V)
    (hU : BlueClique red U) (hUl : U.length = 3) (hUV : ∀ y ∈ U, y ∈ V)
    {x y : Nat} (hx : x ∈ V) (hy : y ∈ V) (hxy : x ≠ y)
    (cx : CzerwonoDo red x T) (cy : CzerwonoDo red y T) (nx : NiebieskoDo red x U) (ny : NiebieskoDo red y U) : False := by
  have h1 := wspolny_czerwony hs hr hT hTl hTV hx hy hxy cx cy
  have h2 := wspolny_niebieski hs hb hU hUl hUV hx hy hxy nx ny
  rw [h1] at h2; exact Bool.false_ne_true h2

/-- krok 3: pojemność czerwonego trójkąta ≤ 3 — czterech niebieskich sąsiadów v czerwono połączonych z tym samym
    czerwonym trójkątem daje niebieską K5 z v -/
theorem pojemnosc_trojkata {red : Nat → Nat → Bool} (hs : Symm red) {V T X : List Nat}
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5)
    (hT : RedClique red T) (hTl : T.length = 3) (hTV : ∀ y ∈ T, y ∈ V)
    {v : Nat} (hv : v ∈ V) (hXl : X.length = 4) (hXn : X.Nodup)
    (hX : ∀ x ∈ X, x ∈ V ∧ x ≠ v ∧ red v x = false ∧ CzerwonoDo red x T) : False := by
  apply hb
  refine ⟨v :: X, ?_, by simp [hXl], ?_, ?_⟩
  · intro z hz; simp at hz; rcases hz with rfl | hz
    · exact hv
    · exact (hX z hz).1
  · exact List.nodup_cons.mpr ⟨fun h => (hX v h).2.1 rfl, hXn⟩
  · intro a ha b hb' hab
    simp only [List.mem_cons] at ha hb'
    rcases ha with rfl | ha <;> rcases hb' with rfl | hb'
    · exact absurd rfl hab
    · exact (hX b hb').2.2.1
    · rw [hs]; exact (hX a ha).2.2.1
    · exact wspolny_czerwony hs hr hT hTl hTV (hX a ha).1 (hX b hb').1 hab (hX a ha).2.2.2 (hX b hb').2.2.2

/-- krok 2: przy czerwonym stopniu 24 w K42 każdy niebieski sąsiad x ma świadka twardości: czerwony trójkąt
    w czerwonym sąsiedztwie v, z którym x jest czerwono połączony -/
theorem swiadek_istnieje (h45 : Ramsey 4 5 25) {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V)
    (hdeg : (redNbhd red V v).length = 24) {x : Nat} (hx : x ∈ V) (hxv : x ≠ v) (hblue : red v x = false) :
    ∃ T : List Nat, T.length = 3 ∧ RedClique red T ∧ (∀ y ∈ T, y ∈ V ∧ red v y = true) ∧ CzerwonoDo red x T := by
  have hw := twarda_niebieska_przy_pelnym_czerwonym 4 4 25 h45 red hs V hV v x hv hx (Ne.symm hxv) hblue (by omega)
  -- para (v,x) to jedyna zmieniona krawędź
  have hpara : ∀ a b, ¬ ((a = v ∧ b = x) ∨ (a = x ∧ b = v)) → flip red v x a b = red a b := fun a b h => flip_other h
  rcases hw with ⟨S, hSV, hSl, hSn, hSc⟩ | ⟨S, hSV, hSl, hSn, hSc⟩
  · -- czerwona K5 w przełożonym: musi zawierać v i x
    by_cases hvS : v ∈ S
    · by_cases hxS : x ∈ S
      · let T := (S.erase v).erase x
        have hxe : x ∈ S.erase v := (List.mem_erase_of_ne hxv).mpr hxS
        have hTl : T.length = 3 := by
          simp only [T, List.length_erase_of_mem hxe, List.length_erase_of_mem hvS, hSl]
        have hTn : T.Nodup := (hSn.erase v).erase x
        have hmem : ∀ y ∈ T, y ∈ S ∧ y ≠ v ∧ y ≠ x := by
          intro y hy
          have h1 := (List.Nodup.mem_erase_iff (hSn.erase v)).mp hy
          have h2 := (List.Nodup.mem_erase_iff hSn).mp h1.2
          exact ⟨h2.2, h2.1, h1.1⟩
        refine ⟨T, hTl, ⟨hTn, fun a ha b hb' hab => ?_⟩, fun y hy => ⟨hSV y (hmem y hy).1, ?_⟩, ?_, fun y hy => ?_⟩
        · have := hSc a (hmem a ha).1 b (hmem b hb').1 hab
          rwa [hpara a b (by
            intro h; rcases h with ⟨h1, _⟩ | ⟨_, h2⟩
            · exact (hmem a ha).2.1 h1
            · exact (hmem b hb').2.1 h2)] at this
        · have := hSc v hvS y (hmem y hy).1 (Ne.symm (hmem y hy).2.1)
          rwa [hpara v y (by
            intro h; rcases h with ⟨_, h2⟩ | ⟨h1, _⟩
            · exact (hmem y hy).2.2 h2
            · exact hxv h1.symm)] at this
        · intro hxT; exact (hmem x hxT).2.2 rfl
        · have := hSc x hxS y (hmem y hy).1 (Ne.symm (hmem y hy).2.2)
          rwa [hpara x y (by
            intro h; rcases h with ⟨h1, _⟩ | ⟨_, h2⟩
            · exact hxv h1
            · exact (hmem y hy).2.1 h2)] at this
      · exfalso; apply hr
        refine ⟨S, hSV, hSl, hSn, fun a ha b hb' hab => ?_⟩
        have := hSc a ha b hb' hab
        rwa [hpara a b (by
          intro h; rcases h with ⟨_, h2⟩ | ⟨h1, _⟩
          · exact hxS (h2 ▸ hb')
          · exact hxS (h1 ▸ ha))] at this
    · exfalso; apply hr
      refine ⟨S, hSV, hSl, hSn, fun a ha b hb' hab => ?_⟩
      have := hSc a ha b hb' hab
      rwa [hpara a b (by
        intro h; rcases h with ⟨h1, _⟩ | ⟨_, h2⟩
        · exact hvS (h1 ▸ ha)
        · exact hvS (h2 ▸ hb'))] at this
  · -- niebieska K5 w przełożonym nie może używać krawędzi vx (ta jest teraz czerwona), więc jest niebieska w red
    exfalso; apply hb
    refine ⟨S, hSV, hSl, hSn, fun a ha b hb' hab => ?_⟩
    have := hSc a ha b hb' hab
    by_cases h : (a = v ∧ b = x) ∨ (a = x ∧ b = v)
    · exfalso
      rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
      · unfold flip at this; simp [hblue] at this
      · unfold flip at this; simp [hs a b, hblue] at this
    · rwa [hpara a b h] at this

end RamseyCore
