import RamseyCore.Stopien21
import RamseyCore.Swiadek
import RamseyCore.ZeroLadunek

/-!
  Kolorowania maksymalne (argument ekstremalny z opracowania GPT na podstawie notatek M. Machury; sprawdzony
  i sformalizowany przez Claude, 31.12.2026). Lean 4 core.

  * `istnieje_maksymalne`: każde dobre kolorowanie V da się rozszerzyć (tylko zmiany niebieskie → czerwone)
    do dobrego kolorowania, w którym KAŻDA niebieska krawędź jest twarda (przełożenie jej na czerwoną psuje dobroć).
  * `swiadek_z_twardosci`: twarda niebieska krawędź vx ma świadka — czerwony trójkąt w czerwonym sąsiedztwie v,
    z którym x jest czerwono połączony; bez żadnego założenia o stopniu.
  * `redukcja_maksymalna`: R(5,5) ≤ 43 wynika z trzech zdań o kolorowaniach maksymalnych:
    w dobrym K43 ze wszystkimi niebieskimi krawędziami twardymi nie ma wierzchołka czerwonego stopnia 22, 23 ani 24.
    (Parzystość daje wierzchołek stopnia ≥ 22 w jednym z kolorów; maksymalizacja nie obniża stopni; okno ≤ 24.)
-/

namespace RamseyCore

def Dobry (red : Nat → Nat → Bool) (V : List Nat) : Prop := ¬ HasRed red V 5 ∧ ¬ HasBlue red V 5

/-- każda niebieska krawędź w V jest twarda -/
def WszystkieTwarde (red : Nat → Nat → Bool) (V : List Nat) : Prop :=
  ∀ a ∈ V, ∀ b ∈ V, a ≠ b → red a b = false → ¬ Dobry (flip red a b) V

/-- w dobrym, maksymalnym K43 nie ma wierzchołka czerwonego stopnia k -/
def BrakTwardego43 (k : Nat) : Prop :=
  ∀ red, Symm red → ∀ V : List Nat, V.Nodup → V.length = 43 → Dobry red V → WszystkieTwarde red V →
    ∀ v ∈ V, (redNbhd red V v).length ≠ k

theorem flip_rosnie {red : Nat → Nat → Bool} (hs : Symm red) {a b : Nat} (hr : red a b = false) :
    ∀ x y, red x y = true → flip red a b x y = true := by
  intro x y h
  unfold flip
  by_cases hc : (x = a ∧ y = b) ∨ (x = b ∧ y = a)
  · exfalso
    rcases hc with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · subst h1; subst h2; rw [hr] at h; exact Bool.false_ne_true h
    · subst h1; subst h2; rw [hs, hr] at h; exact Bool.false_ne_true h
  · simp [hc, h]

theorem filtr_le {α : Type} (q q' : α → Bool) (h : ∀ p, q' p = true → q p = true) :
    ∀ P : List α, (P.filter q').length ≤ (P.filter q).length
  | [] => Nat.le_refl _
  | a :: P => by
    have ih := filtr_le q q' h P
    by_cases h1 : q' a = true
    · have h2 := h a h1
      simp [h1, h2]; omega
    · by_cases h2 : q a = true
      · simp [h1, h2]; omega
      · simp [h1, h2]; omega

theorem filtr_lt {α : Type} (q q' : α → Bool) (h : ∀ p, q' p = true → q p = true) (p0 : α)
    (h1 : q p0 = true) (h2 : q' p0 = false) : ∀ P : List α, p0 ∈ P → (P.filter q').length < (P.filter q).length
  | [], hm => absurd hm (List.not_mem_nil)
  | a :: P, hm => by
    rcases List.mem_cons.mp hm with e | hm'
    · subst e
      have := filtr_le q q' h P
      simp [h1, h2]; omega
    · have ih := filtr_lt q q' h p0 h1 h2 P hm'
      by_cases g1 : q' a = true
      · have g2 := h a g1
        simp [g1, g2]; omega
      · by_cases g2 : q a = true
        · simp [g1, g2]; omega
        · simp [g1, g2]; omega

def pary (V : List Nat) : List (Nat × Nat) := V.flatMap (fun a => V.map (fun b => (a, b)))

/-- liczba niebieskich par uporządkowanych w V -/
def licz (red : Nat → Nat → Bool) (V : List Nat) : Nat :=
  ((pary V).filter (fun p => p.1 != p.2 && !red p.1 p.2)).length

theorem mem_pary {V : List Nat} {a b : Nat} (ha : a ∈ V) (hb : b ∈ V) : (a, b) ∈ pary V := by
  simp only [pary, List.mem_flatMap, List.mem_map]
  exact ⟨a, ha, b, hb, rfl⟩

theorem licz_flip_lt {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} {a b : Nat}
    (ha : a ∈ V) (hb : b ∈ V) (hab : a ≠ b) (hr : red a b = false) : licz (flip red a b) V < licz red V := by
  unfold licz
  apply filtr_lt _ _ _ (a, b) _ _ (pary V) (mem_pary ha hb)
  · intro p hp
    simp only [Bool.and_eq_true, Bool.not_eq_true'] at hp ⊢
    refine ⟨hp.1, ?_⟩
    cases e : red p.1 p.2
    · rfl
    · rw [flip_rosnie hs hr _ _ e] at hp; exact absurd hp.2 (by simp)
  · simp [hab, hr]
  · simp [flip, hr]

/-- **istnieje kolorowanie maksymalne**: rozszerzenie dobrego kolorowania, w którym każda niebieska krawędź jest twarda -/
theorem istnieje_maksymalne (V : List Nat) : ∀ n red, Symm red → Dobry red V → licz red V = n →
    ∃ r, Symm r ∧ Dobry r V ∧ (∀ x y, red x y = true → r x y = true) ∧ WszystkieTwarde r V := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro red hs hd hn
    by_cases hm : WszystkieTwarde red V
    · exact ⟨red, hs, hd, fun _ _ h => h, hm⟩
    · have hex : ∃ a ∈ V, ∃ b ∈ V, a ≠ b ∧ red a b = false ∧ Dobry (flip red a b) V := by
        apply Classical.byContradiction
        intro hne; apply hm
        intro a ha b hb hab hr hdob
        exact hne ⟨a, ha, b, hb, hab, hr, hdob⟩
      obtain ⟨a, ha, b, hb, hab, hr, hdob⟩ := hex
      have hlt : licz (flip red a b) V < n := hn ▸ licz_flip_lt hs ha hb hab hr
      obtain ⟨r, h1, h2, h3, h4⟩ := ih _ hlt (flip red a b) (flip_symm hs a b) hdob rfl
      exact ⟨r, h1, h2, fun x y h => h3 x y (flip_rosnie hs hr x y h), h4⟩

/-- **świadek z samej twardości**: twarda niebieska krawędź vx ⇒ czerwony trójkąt T w czerwonym sąsiedztwie v,
    z którym x jest czerwono połączony (bez założeń o stopniu) -/
theorem swiadek_z_twardosci {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat}
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) {v x : Nat} (hxv : x ≠ v) (hblue : red v x = false)
    (ht : ¬ Dobry (flip red v x) V) :
    ∃ T : List Nat, T.length = 3 ∧ RedClique red T ∧ (∀ y ∈ T, y ∈ V ∧ red v y = true) ∧ CzerwonoDo red x T := by
  have hw : HasRed (flip red v x) V 5 ∨ HasBlue (flip red v x) V 5 := by
    apply Classical.byContradiction; intro hn
    exact ht ⟨fun h => hn (Or.inl h), fun h => hn (Or.inr h)⟩
  have hpara : ∀ a b, ¬ ((a = v ∧ b = x) ∨ (a = x ∧ b = v)) → flip red v x a b = red a b := fun a b h => flip_other h
  rcases hw with ⟨S, hSV, hSl, hSn, hSc⟩ | ⟨S, hSV, hSl, hSn, hSc⟩
  · by_cases hvS : v ∈ S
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
  · exfalso; apply hb
    refine ⟨S, hSV, hSl, hSn, fun a ha b hb' hab => ?_⟩
    have := hSc a ha b hb' hab
    by_cases h : (a = v ∧ b = x) ∨ (a = x ∧ b = v)
    · exfalso
      rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
      · unfold flip at this; simp [hblue] at this
      · unfold flip at this; simp [hs a b, hblue] at this
    · rwa [hpara a b h] at this

/-- pomocnicze: dobre K43 z wierzchołkiem czerwonego stopnia ≥ 22 jest wykluczone przez trzy zdania maksymalne -/
theorem przez_maksymalne (h45 : Ramsey 4 5 25) (h22 : BrakTwardego43 22) (h23 : BrakTwardego43 23)
    (h24 : BrakTwardego43 24) {c : Nat → Nat → Bool} (hs : Symm c) {W : List Nat} (hWn : W.Nodup) (hWl : W.length = 43)
    (hd : Dobry c W) {w : Nat} (hw : w ∈ W) (h : 22 ≤ (redNbhd c W w).length) : False := by
  obtain ⟨r, rs, rd, rge, rt⟩ := istnieje_maksymalne W _ c hs hd rfl
  have hmono : (redNbhd c W w).length ≤ (redNbhd r W w).length :=
    filtr_le _ _ (fun p hp => by
      simp only [Bool.and_eq_true] at hp ⊢; exact ⟨hp.1, rge _ _ hp.2⟩) W
  obtain ⟨_, d2, _⟩ := stopnie43 h45 r rs W hWn hWl rd.1 rd.2 w hw
  have e : (redNbhd r W w).length = (W.filter (fun x => x != w && r w x)).length := rfl
  have : (redNbhd r W w).length = 22 ∨ (redNbhd r W w).length = 23 ∨ (redNbhd r W w).length = 24 := by omega
  rcases this with e2 | e2 | e2
  · exact h22 r rs W hWn hWl rd rt w hw e2
  · exact h23 r rs W hWn hWl rd rt w hw e2
  · exact h24 r rs W hWn hWl rd rt w hw e2

/-- **R(5,5) ≤ 43 z trzech zdań o kolorowaniach maksymalnych** (wszystkie niebieskie krawędzie twarde):
    brak czerwonego stopnia 22, 23, 24 -/
theorem redukcja_maksymalna (h45 : Ramsey 4 5 25)
    (h22 : BrakTwardego43 22) (h23 : BrakTwardego43 23) (h24 : BrakTwardego43 24) : Ramsey 5 5 43 := by
  intro red hs V hV hl
  apply Classical.byContradiction
  intro hno
  have hr : ¬ HasRed red V 5 := fun h => hno (Or.inl h)
  have hb : ¬ HasBlue red V 5 := fun h => hno (Or.inr h)
  let W := V.take 43
  have hWn : W.Nodup := List.Nodup.sublist (List.take_sublist 43 V) hV
  have hWl : W.length = 43 := by simp [W]; omega
  have hWV : ∀ x ∈ W, x ∈ V := fun x hx => List.mem_of_mem_take hx
  have hrW : ¬ HasRed red W 5 := fun h => hr (twarda_rosnie_red red W V hWV 5 h)
  have hbW : ¬ HasBlue red W 5 := fun h => hb (twarda_rosnie_blue red W V hWV 5 h)
  have hrc : ¬ HasRed (fun x y => !red x y) W 5 := fun h => hbW (hasRed_compl h)
  have hbc : ¬ HasBlue (fun x y => !red x y) W 5 := fun h => hrW (hasBlue_compl h)
  by_cases key : ∃ w ∈ W, 22 ≤ (redNbhd red W w).length ∨ 22 ≤ (blueNbhd red W w).length
  · obtain ⟨w, hw, h | h⟩ := key
    · exact przez_maksymalne h45 h22 h23 h24 hs hWn hWl ⟨hrW, hbW⟩ hw h
    · have hc : (redNbhd (fun x y => !red x y) W w).length = (blueNbhd red W w).length := by rw [redNbhd_compl]
      exact przez_maksymalne h45 h22 h23 h24 (compl_symm hs) hWn hWl ⟨hrc, hbc⟩ hw (hc ▸ h)
  · -- wszystkie stopnie równe 21: parzystość
    have wszystkie : ∀ w ∈ W, (redNbhd red W w).length = 21 := by
      intro w hw
      obtain ⟨_, _, d3⟩ := stopnie43 h45 red hs W hWn hWl hrW hbW w hw
      have e1 : (redNbhd red W w).length = (W.filter (fun x => x != w && red w x)).length := rfl
      have e2 : (blueNbhd red W w).length = (W.filter (fun x => x != w && !red w x)).length := rfl
      have n1 : ¬ 22 ≤ (redNbhd red W w).length := fun h => key ⟨w, hw, Or.inl h⟩
      have n2 : ¬ 22 ≤ (blueNbhd red W w).length := fun h => key ⟨w, hw, Or.inr h⟩
      omega
    have hp := suma_stopni_parzysta red hs W hWn
    rw [suma_stala_lista _ 21 W wszystkie, hWl] at hp
    exact absurd hp (by decide)

/-- zdania maksymalne wynikają ze zwykłych (zbiór kolorowań maksymalnych ⊆ zbiór dobrych) -/
theorem brak_do_twardego (k : Nat) (h : BrakStopnia43 k) : BrakTwardego43 k :=
  fun red hs V hV hl hd _ v hv => h red hs V hV hl hd.1 hd.2 v hv

end RamseyCore
