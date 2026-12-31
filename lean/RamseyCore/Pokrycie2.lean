import RamseyCore.Pokrycie
import RamseyCore.DwaSwiadki

/-!
  Prawa pokrycia z propozycji GPT (31.12.2026; sprawdzone i sformalizowane przez Claude). Lean 4 core.

  * `pokrycie_kliki` (ogólne): v, A = czerwone sąsiedztwo v, X niebieska klika (rozmiar k). D = wierzchołki A poza X niebiesko
    połączone z całym X. D nie ma czerwonej K4 (z v dałaby czerwoną K5) ani niebieskiej K_r przy k + r = 5 (z X dałaby niebieską K5),
    więc |D| < R(4, r). Przy |A| = 24 czerwone sąsiedztwa X w A pokrywają co najmniej 24 − 3 = 21 (k = 3), 24 − 8 = 16 (k = 2),
    24 − 17 = 7 (k = 1) wierzchołków. Wersja z zamienionymi kolorami (czerwony trójkąt w A, pokrycie niebieskie w B) to to samo
    twierdzenie dla dopełnienia kolorowania.
  * `pokrycie_wewnatrz_B`: S — największy zbiór bez czerwonej K4 w B; X ⊆ B ∖ S niebieska klika; H ⊆ S trafia każdy czerwony trójkąt
    w S czerwono połączony z którymś x ∈ X ⇒ |X| ≤ |H|.
-/

namespace RamseyCore

theorem hasBlue_przez_dop {red : Nat → Nat → Bool} {V : List Nat} {k : Nat}
    (h : HasRed (fun x y => !red x y) V k) : HasBlue red V k := hasRed_compl h

/-- **pokrycie przez niebieską klikę** (ogólne, z R(4, r)) -/
theorem pokrycie_kliki {r m : Nat} (hR : Ramsey 4 r m) {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat}
    (hV : V.Nodup) (hr5 : ¬ HasRed red V 5) (hb5 : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V) {X : List Nat}
    (hX : BlueClique red X) (hXV : ∀ x ∈ X, x ∈ V) (hk : X.length + r = 5) :
    ((redNbhd red V v).filter (fun a => !decide (a ∈ X) && X.all (fun x => !red a x))).length < m := by
  let D := (redNbhd red V v).filter (fun a => !decide (a ∈ X) && X.all (fun x => !red a x))
  have memD : ∀ a ∈ D, a ∈ V ∧ a ≠ v ∧ red v a = true ∧ a ∉ X ∧ ∀ x ∈ X, red a x = false := by
    intro a ha
    have h2 := List.mem_filter.mp ha
    have h1 := List.mem_filter.mp h2.1
    have c1 := h1.2; have c2 := h2.2
    simp only [Bool.and_eq_true, bne_iff_ne, ne_eq] at c1
    simp only [Bool.and_eq_true, Bool.not_eq_true', decide_eq_false_iff_not, List.all_eq_true] at c2
    exact ⟨h1.1, c1.1, c1.2, c2.1, fun x hx => by simpa using c2.2 x hx⟩
  have hDn : D.Nodup := (hV.sublist List.filter_sublist).sublist List.filter_sublist
  apply Classical.byContradiction; intro hlt
  rcases hR red hs D hDn (Nat.le_of_not_lt hlt) with ⟨S, hSD, hSl, hSn, hSc⟩ | ⟨S, hSD, hSl, hSn, hSc⟩
  · -- czerwona K4 w D ⊆ A: z v czerwona K5
    apply hr5
    refine ⟨v :: S, ?_, by simp [hSl], ?_, ?_⟩
    · intro z hz; simp only [List.mem_cons] at hz; rcases hz with rfl | hz
      · exact hv
      · exact (memD z (hSD z hz)).1
    · exact List.nodup_cons.mpr ⟨fun h => (memD v (hSD v h)).2.1 rfl, hSn⟩
    · intro a ha b hb hab
      simp only [List.mem_cons] at ha hb
      rcases ha with rfl | ha <;> rcases hb with rfl | hb
      · exact absurd rfl hab
      · exact (memD b (hSD b hb)).2.2.1
      · rw [hs]; exact (memD a (hSD a ha)).2.2.1
      · exact hSc a ha b hb hab
  · -- niebieska K_r w D razem z X: niebieska K5 (sklejanie w dopełnieniu)
    apply hb5
    apply hasBlue_przez_dop
    refine sklej_czerwone (compl_symm hs) (S := S) (T := X) ⟨hSn, fun a ha b hb hab => by simp [hSc a ha b hb hab]⟩
      ⟨hX.1, fun a ha b hb hab => by simp [hX.2 a ha b hb hab]⟩ (fun s hs' t ht => by simp [(memD s (hSD s hs')).2.2.2.2 t ht])
      (fun s hs' ht => (memD s (hSD s hs')).2.2.2.1 ht) (by omega) ?_
    intro y hy
    rcases List.mem_append.mp hy with h | h
    · exact (memD y (hSD y h)).1
    · exact hXV y h

/-- k = 3 (niebieski trójkąt): co najwyżej 3 wierzchołki A są niebiesko połączone z całym trójkątem -/
theorem pokrycie_trojkat {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr5 : ¬ HasRed red V 5) (hb5 : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V) {X : List Nat}
    (hX : BlueClique red X) (hXV : ∀ x ∈ X, x ∈ V) (hk : X.length = 3) :
    ((redNbhd red V v).filter (fun a => !decide (a ∈ X) && X.all (fun x => !red a x))).length < 4 :=
  pokrycie_kliki (ramsey_symm 2 4 4 (ramsey_two 3)) hs hV hr5 hb5 hv hX hXV (by omega)

/-- k = 2 (niebieska krawędź): co najwyżej 8 -/
theorem pokrycie_para {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr5 : ¬ HasRed red V 5) (hb5 : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V) {X : List Nat}
    (hX : BlueClique red X) (hXV : ∀ x ∈ X, x ∈ V) (hk : X.length = 2) :
    ((redNbhd red V v).filter (fun a => !decide (a ∈ X) && X.all (fun x => !red a x))).length < 9 :=
  pokrycie_kliki (ramsey_symm 3 4 9 R34_eq_9.1) hs hV hr5 hb5 hv hX hXV (by omega)

/-- k = 1 (jeden wierzchołek): co najwyżej 17 -/
theorem pokrycie_wierzcholek {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr5 : ¬ HasRed red V 5) (hb5 : ¬ HasBlue red V 5) {v : Nat} (hv : v ∈ V) {X : List Nat}
    (hX : BlueClique red X) (hXV : ∀ x ∈ X, x ∈ V) (hk : X.length = 1) :
    ((redNbhd red V v).filter (fun a => !decide (a ∈ X) && X.all (fun x => !red a x))).length < 18 :=
  pokrycie_kliki R44_le_18 hs hV hr5 hb5 hv hX hXV (by omega)

/-- **pokrycie wewnątrz B**: S największy zbiór bez czerwonej K4 w B, X ⊆ B ∖ S niebieska klika, H ⊆ S trafia każdy czerwony
    trójkąt w S czerwono połączony z którymś x ∈ X ⇒ |X| ≤ |H| -/
theorem pokrycie_wewnatrz_B {red : Nat → Nat → Bool} {V : List Nat} {v : Nat} {S X H : List Nat}
    (hSn : S.Nodup) (hSB : ∀ y ∈ S, y ∈ Bl red V v) (hS4 : ¬ HasRed red S 4)
    (hmaxS : ∀ U : List Nat, U.Nodup → (∀ u ∈ U, u ∈ Bl red V v) → ¬ HasRed red U 4 → U.length ≤ S.length)
    (hX : BlueClique red X) (hXB : ∀ x ∈ X, x ∈ Bl red V v) (hXS : ∀ x ∈ X, x ∉ S)
    (hHit : ∀ x ∈ X, ∀ T : List Nat, T.length = 3 → RedClique red T → (∀ y ∈ T, y ∈ S) →
      CzerwonoDo red x T → ∃ h ∈ T, h ∈ H) :
    X.length ≤ H.length := by
  let S' := S.filter (fun y => !decide (y ∈ H))
  have memS' : ∀ y ∈ S', y ∈ S ∧ y ∉ H := fun y hy => by
    have h := List.mem_filter.mp hy; exact ⟨h.1, by simpa using h.2⟩
  have hS'n : S'.Nodup := hSn.sublist List.filter_sublist
  let W := S' ++ X
  have hWn : W.Nodup := List.nodup_append.mpr ⟨hS'n, hX.1, fun a ha b hb e => hXS b hb (e ▸ (memS' a ha).1)⟩
  have hWB : ∀ y ∈ W, y ∈ Bl red V v := by
    intro y hy; rcases List.mem_append.mp hy with h | h
    · exact hSB y (memS' y h).1
    · exact hXB y h
  have hW4 : ¬ HasRed red W 4 := by
    rintro ⟨K, hKW, hKl, hKn, hKc⟩
    by_cases hx : ∃ x ∈ K, x ∈ X
    · obtain ⟨x, hxK, hxX⟩ := hx
      let T := K.erase x
      have hTm : ∀ y ∈ T, y ∈ K ∧ y ≠ x := fun y hy => by
        have h := (List.Nodup.mem_erase_iff hKn).mp hy; exact ⟨h.2, h.1⟩
      have hTS' : ∀ y ∈ T, y ∈ S' := by
        intro y hy
        rcases List.mem_append.mp (hKW y (hTm y hy).1) with h | h
        · exact h
        · exfalso
          have e1 := hKc x hxK y (hTm y hy).1 (Ne.symm (hTm y hy).2)
          rw [hX.2 x hxX y h (Ne.symm (hTm y hy).2)] at e1
          exact Bool.false_ne_true e1
      obtain ⟨h, hhT, hhH⟩ := hHit x hxX T (by simp only [T, List.length_erase_of_mem hxK, hKl])
        ⟨hKn.erase x, fun a ha b hb hab => hKc a (hTm a ha).1 b (hTm b hb).1 hab⟩
        (fun y hy => (memS' y (hTS' y hy)).1)
        ⟨fun hxT => (hTm x hxT).2 rfl, fun y hy => hKc x hxK y (hTm y hy).1 (Ne.symm (hTm y hy).2)⟩
      exact (memS' h (hTS' h hhT)).2 hhH
    · apply hS4
      refine ⟨K, fun y hy => ?_, hKl, hKn, hKc⟩
      rcases List.mem_append.mp (hKW y hy) with h | h
      · exact (memS' y h).1
      · exact absurd ⟨y, hy, h⟩ hx
  have hle := hmaxS W hWn hWB hW4
  have hsplit : (S.filter (fun y => decide (y ∈ H))).length + S'.length = S.length := dl_podzial _ S
  have hH : (S.filter (fun y => decide (y ∈ H))).length ≤ H.length :=
    dl_podzbioru _ _ (hSn.sublist List.filter_sublist) (fun y hy => of_decide_eq_true (List.mem_filter.mp hy).2)
  have e : W.length = S'.length + X.length := List.length_append
  omega

end RamseyCore
