import RamseyCore.Czworka
import RamseyCore.Swiadek

/-!
  Prawo pokrycia świadków (propozycja GPT na podstawie notatek M. Machury; sprawdzone i sformalizowane przez Claude, 31.12.2026).
  Lean 4 core.

  Dobre kolorowanie, wierzchołek v, A = czerwone sąsiedztwo v. Niech X ⊆ B (niebieskie sąsiedztwo v) będzie niebieską kliką,
  a H ⊆ A zbiorem, który trafia każdego świadka (czerwony trójkąt T ⊆ A czerwono połączony z x) każdego x ∈ X.
  Wtedy (A ∖ H) ∪ X nie zawiera czerwonej K4 (ma najwyżej jeden wierzchołek X, a jego czerwony trójkąt w A ∖ H byłby
  nietrafionym świadkiem; czerwona K4 w samym A dałaby z v czerwoną K5) ani niebieskiej K5 (jest w dobrym kolorowaniu).
  Z R(4,5) = 25 ma więc najwyżej 24 wierzchołki:  |A| − |H| + |X| ≤ 24.  Przy |A| = 24:  τ(świadkowie X) ≥ |X|.
  Prawo nie zależy od częstości profili; dla X = {x} daje istnienie świadka.
-/

namespace RamseyCore

theorem dl_podzial (p : Nat → Bool) : ∀ L : List Nat, (L.filter p).length + (L.filter (fun y => !p y)).length = L.length
  | [] => rfl
  | a :: L => by
    have ih := dl_podzial p L
    by_cases h : p a = true
    · simp [h]; omega
    · simp [h]; omega

/-- **prawo pokrycia świadków**: |A| + |X| ≤ 24 + |H| dla niebieskiej kliki X w B i zbioru H trafiającego wszystkich jej świadków -/
theorem pokrycie_swiadkow (h45 : Ramsey 4 5 25) {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V) {X H : List Nat}
    (hX : BlueClique red X) (hXV : ∀ x ∈ X, x ∈ V ∧ x ≠ v ∧ red v x = false)
    (hHit : ∀ x ∈ X, ∀ T : List Nat, T.length = 3 → RedClique red T → (∀ y ∈ T, y ∈ redNbhd red V v) →
      CzerwonoDo red x T → ∃ h ∈ T, h ∈ H) :
    (redNbhd red V v).length + X.length ≤ 24 + H.length := by
  let A := redNbhd red V v
  have memA : ∀ y ∈ A, y ∈ V ∧ y ≠ v ∧ red v y = true := by
    intro y hy
    have h := List.mem_filter.mp hy
    have c := h.2
    simp only [Bool.and_eq_true, bne_iff_ne, ne_eq] at c
    exact ⟨h.1, c.1, c.2⟩
  have hAn : A.Nodup := hV.sublist List.filter_sublist
  let A' := A.filter (fun y => !decide (y ∈ H))
  have memA' : ∀ y ∈ A', y ∈ A ∧ y ∉ H := by
    intro y hy
    have h := List.mem_filter.mp hy
    exact ⟨h.1, by simpa using h.2⟩
  have hA'n : A'.Nodup := hAn.sublist List.filter_sublist
  have hdisj : ∀ y ∈ A', y ∉ X := by
    intro y hy hyX
    have h1 := (memA y (memA' y hy).1).2.2
    rw [(hXV y hyX).2.2] at h1; exact Bool.false_ne_true h1
  let W := A' ++ X
  have hWn : W.Nodup := List.nodup_append.mpr ⟨hA'n, hX.1, fun a ha b hb e => hdisj a ha (e ▸ hb)⟩
  have hWV : ∀ y ∈ W, y ∈ V := by
    intro y hy
    rcases List.mem_append.mp hy with h | h
    · exact (memA y (memA' y h).1).1
    · exact (hXV y h).1
  have hsplit : (A.filter (fun y => decide (y ∈ H))).length + A'.length = A.length := dl_podzial _ A
  have hle : (A.filter (fun y => decide (y ∈ H))).length ≤ H.length :=
    dl_podzbioru _ _ (hAn.sublist List.filter_sublist) (fun y hy => by simpa using (List.mem_filter.mp hy).2)
  apply Classical.byContradiction; intro hlt
  have hW : 25 ≤ W.length := by
    have e : W.length = A'.length + X.length := List.length_append
    have e2 : A.length = (redNbhd red V v).length := rfl
    omega
  rcases h45 red hs W hWn hW with ⟨S, hSW, hSl, hSn, hSc⟩ | ⟨S, hSW, hSl, hSc⟩
  · -- czerwona K4 S w W
    by_cases hx : ∃ x ∈ S, x ∈ X
    · obtain ⟨x, hxS, hxX⟩ := hx
      let T := S.erase x
      have hTmem : ∀ y ∈ T, y ∈ S ∧ y ≠ x := by
        intro y hy
        have h := (List.Nodup.mem_erase_iff hSn).mp hy
        exact ⟨h.2, h.1⟩
      have hTA' : ∀ y ∈ T, y ∈ A' := by
        intro y hy
        rcases List.mem_append.mp (hSW y (hTmem y hy).1) with h | h
        · exact h
        · exfalso
          have e1 := hSc x hxS y (hTmem y hy).1 (Ne.symm (hTmem y hy).2)
          rw [hX.2 x hxX y h (Ne.symm (hTmem y hy).2)] at e1
          exact Bool.false_ne_true e1
      have hTl : T.length = 3 := by simp only [T, List.length_erase_of_mem hxS, hSl]
      obtain ⟨h, hhT, hhH⟩ := hHit x hxX T hTl
        ⟨hSn.erase x, fun a ha b hb' hab => hSc a (hTmem a ha).1 b (hTmem b hb').1 hab⟩
        (fun y hy => (memA' y (hTA' y hy)).1)
        ⟨fun hxT => (hTmem x hxT).2 rfl, fun y hy => hSc x hxS y (hTmem y hy).1 (Ne.symm (hTmem y hy).2)⟩
      exact (memA' h (hTA' h hhT)).2 hhH
    · -- S ⊆ A: z v czerwona K5
      have hSA : ∀ y ∈ S, y ∈ A := by
        intro y hy
        rcases List.mem_append.mp (hSW y hy) with h | h
        · exact (memA' y h).1
        · exact absurd ⟨y, hy, h⟩ hx
      apply hr
      refine ⟨v :: S, ?_, by simp [hSl], ?_, ?_⟩
      · intro z hz; simp only [List.mem_cons] at hz; rcases hz with rfl | hz
        · exact hv
        · exact (memA z (hSA z hz)).1
      · exact List.nodup_cons.mpr ⟨fun h => (memA v (hSA v h)).2.1 rfl, hSn⟩
      · intro a ha b hb' hab
        simp only [List.mem_cons] at ha hb'
        rcases ha with rfl | ha <;> rcases hb' with rfl | hb'
        · exact absurd rfl hab
        · exact (memA b (hSA b hb')).2.2
        · rw [hs]; exact (memA a (hSA a ha)).2.2
        · exact hSc a ha b hb' hab
  · exact hb ⟨S, fun y hy => hWV y (hSW y hy), hSl, hSc⟩

/-- przy stopniu 24: każdy zbiór trafiający wszystkich świadków niebieskiej kliki X ⊆ B ma co najmniej |X| wierzchołków -/
theorem pokrycie24 (h45 : Ramsey 4 5 25) {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V) (hdeg : (redNbhd red V v).length = 24)
    {X H : List Nat} (hX : BlueClique red X) (hXV : ∀ x ∈ X, x ∈ V ∧ x ≠ v ∧ red v x = false)
    (hHit : ∀ x ∈ X, ∀ T : List Nat, T.length = 3 → RedClique red T → (∀ y ∈ T, y ∈ redNbhd red V v) →
      CzerwonoDo red x T → ∃ h ∈ T, h ∈ H) :
    X.length ≤ H.length := by
  have := pokrycie_swiadkow h45 hs hV hr hb hv hX hXV hHit; omega

/-- **prawo zastępowania (matka praw pokrycia)**: w dobrym kolorowaniu każdy zbiór wierzchołków bez czerwonej K4 ma
    najwyżej 24 elementy (R(4,5) = 25; niebieskiej K5 nie ma nigdzie). `pokrycie_swiadkow` to przypadek U = (A ∖ H) ∪ X;
    każdy inny sposób złożenia U z kawałków A, B i innych sąsiedztw daje kolejne prawo tego typu. -/
theorem zastepowanie (h45 : Ramsey 4 5 25) {red : Nat → Nat → Bool} (hs : Symm red) {V U : List Nat}
    (hb : ¬ HasBlue red V 5) (hU : U.Nodup) (hUV : ∀ y ∈ U, y ∈ V) (hr4 : ¬ HasRed red U 4) : U.length ≤ 24 := by
  apply Classical.byContradiction; intro h
  rcases h45 red hs U hU (by omega) with h1 | ⟨S, hS, hSl, hSc⟩
  · exact hr4 h1
  · exact hb ⟨S, fun y hy => hUV y (hS y hy), hSl, hSc⟩

/-- to samo w drugim kolorze z R(4,4) = 18: zbiór bez czerwonej K4 i bez niebieskiej K4 ma najwyżej 17 elementów -/
theorem zastepowanie44 {red : Nat → Nat → Bool} (hs : Symm red) {U : List Nat} (hU : U.Nodup)
    (hr4 : ¬ HasRed red U 4) (hb4 : ¬ HasBlue red U 4) : U.length ≤ 17 := by
  apply Classical.byContradiction; intro h
  rcases R44_le_18 red hs U hU (by omega) with h1 | h1
  · exact hr4 h1
  · exact hb4 h1

end RamseyCore
