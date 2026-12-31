import RamseyCore.Maksymalne

/-!
  Kaskada twardości (kierunek z opracowania GPT na podstawie notatek M. Machury; sprawdzony i sformalizowany
  przez Claude, 31.12.2026). Lean 4 core.

  * `stopien_po_flipie`: przełożenie krawędzi vx zmienia czerwony stopień v dokładnie o ±1.
  * `kaskada_niebieska`: jeśli żadne dobre kolorowanie nie ma wierzchołka stopnia k+1, to każda niebieska krawędź
    przy wierzchołku stopnia k jest twarda (wersje K42 i K43).
  * `kaskada_czerwona`: jeśli wykluczony jest stopień k−1, każda czerwona krawędź przy wierzchołku stopnia k jest twarda.
  * `most_20_22`: po wykluczeniu stopni 23 i 24 w K43 (więc i 19, 18 z dopełnienia) każda krawędź między
    wierzchołkiem stopnia 20 a wierzchołkiem stopnia 22 jest twarda, niezależnie od koloru.
  Każde wykluczenie skrajnego stopnia wymusza twardość na następnym poziomie — dowód można budować kaskadowo.
-/

namespace RamseyCore

theorem flip_comm (c : Nat → Nat → Bool) (u v : Nat) : flip c u v = flip c v u := by
  funext x y
  unfold flip
  by_cases h : (x = u ∧ y = v) ∨ (x = v ∧ y = u)
  · have h' : (x = v ∧ y = u) ∨ (x = u ∧ y = v) := h.symm
    simp [h, h']
  · have h' : ¬((x = v ∧ y = u) ∨ (x = u ∧ y = v)) := fun g => h g.symm
    simp [h, h']

/-- długości filtrów dwóch predykatów różniących się tylko w x (x raz w liście) -/
theorem filtr_zmiana (p p' : Nat → Bool) (x : Nat) (hz : ∀ w, w ≠ x → p' w = p w) :
    ∀ L : List Nat, L.Nodup → x ∈ L →
      (L.filter p').length + (if p x then 1 else 0) = (L.filter p).length + (if p' x then 1 else 0)
  | [], _, h => absurd h List.not_mem_nil
  | a :: L, hn, hm => by
    have hnL := (List.nodup_cons.mp hn)
    by_cases e : a = x
    · subst e
      have hc : L.filter p' = L.filter p :=
        List.filter_congr (fun w hw => hz w (fun h => hnL.1 (h ▸ hw)))
      by_cases h1 : p a = true <;> by_cases h2 : p' a = true <;> simp [h1, h2, hc] <;> omega
    · have ih := filtr_zmiana p p' x hz L hnL.2 ((List.mem_cons.mp hm).resolve_left (Ne.symm e))
      have ha := hz a e
      by_cases h1 : p a = true
      · have h2 : p' a = true := ha ▸ h1
        simp [h1, h2]; omega
      · have h2 : ¬ p' a = true := ha ▸ h1
        simp [h1, h2]; omega

/-- przełożenie vx zmienia czerwony stopień v o ±1 -/
theorem stopien_po_flipie (red : Nat → Nat → Bool) {V : List Nat} (hV : V.Nodup) {v x : Nat} (hx : x ∈ V) (hxv : x ≠ v) :
    (redNbhd (flip red v x) V v).length + (if red v x then 1 else 0)
      = (redNbhd red V v).length + (if red v x then 0 else 1) := by
  have hz : ∀ w, w ≠ x → (w != v && flip red v x v w) = (w != v && red v w) := by
    intro w hw
    rw [flip_other (by intro h; rcases h with ⟨_, h2⟩ | ⟨h1, _⟩; exact hw h2; exact hxv h1.symm)]
  have := filtr_zmiana (fun w => w != v && red v w) (fun w => w != v && flip red v x v w) x hz V hV hx
  have hxv' : (x != v) = true := by simp [hxv]
  have hf : flip red v x v x = !red v x := by unfold flip; simp
  unfold redNbhd
  cases e : red v x <;> simp [hxv', hf, e] at this ⊢ <;> omega

/-- **kaskada (niebieska)**: wykluczony stopień k+1 ⇒ każda niebieska krawędź przy wierzchołku stopnia k jest twarda -/
theorem kaskada_niebieska {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup) {k : Nat}
    (hB : ∀ r, Symm r → Dobry r V → ∀ w ∈ V, (redNbhd r V w).length ≠ k + 1)
    {v x : Nat} (hv : v ∈ V) (hx : x ∈ V) (hxv : x ≠ v) (hdeg : (redNbhd red V v).length = k) (hb : red v x = false) :
    ¬ Dobry (flip red v x) V := by
  intro hd
  have := stopien_po_flipie red hV hx hxv
  simp [hb] at this
  exact hB _ (flip_symm hs v x) hd v hv (by omega)

/-- **kaskada (czerwona)**: wykluczony stopień k−1 ⇒ każda czerwona krawędź przy wierzchołku stopnia k jest twarda -/
theorem kaskada_czerwona {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup) {k : Nat}
    (hB : ∀ r, Symm r → Dobry r V → ∀ w ∈ V, (redNbhd r V w).length + 1 ≠ k)
    {v x : Nat} (hv : v ∈ V) (hx : x ∈ V) (hxv : x ≠ v) (hdeg : (redNbhd red V v).length = k) (hr : red v x = true) :
    ¬ Dobry (flip red v x) V := by
  intro hd
  have := stopien_po_flipie red hV hx hxv
  simp [hr] at this
  exact hB _ (flip_symm hs v x) hd v hv (by omega)

/-- dopełnienie: wykluczenie czerwonego stopnia k w dobrym K43 wyklucza czerwony stopień 42 − k -/
theorem brak_dopelnienie (h45 : Ramsey 4 5 25) {k : Nat} (h : BrakStopnia43 k) : BrakStopnia43 (42 - k) := by
  intro red hs V hV hl hr hb v hv hdeg
  have hrc : ¬ HasRed (fun x y => !red x y) V 5 := fun g => hb (hasRed_compl g)
  have hbc : ¬ HasBlue (fun x y => !red x y) V 5 := fun g => hr (hasBlue_compl g)
  obtain ⟨_, _, d3⟩ := stopnie43 h45 red hs V hV hl hr hb v hv
  have e1 : (redNbhd red V v).length = (V.filter (fun x => x != v && red v x)).length := rfl
  have hc : (redNbhd (fun x y => !red x y) V v).length = (blueNbhd red V v).length := by rw [redNbhd_compl]
  have e2 : (blueNbhd red V v).length = (V.filter (fun x => x != v && !red v x)).length := rfl
  exact h _ (compl_symm hs) V hV hl hrc hbc v hv (by omega)

/-- wersje dla K43 -/
theorem kaskada43_niebieska {k : Nat} (h : BrakStopnia43 (k + 1)) {red : Nat → Nat → Bool} (hs : Symm red)
    {V : List Nat} (hV : V.Nodup) (hl : V.length = 43) {v x : Nat} (hv : v ∈ V) (hx : x ∈ V) (hxv : x ≠ v)
    (hdeg : (redNbhd red V v).length = k) (hb : red v x = false) : ¬ Dobry (flip red v x) V :=
  kaskada_niebieska hs hV (fun r rs rd w hw => h r rs V hV hl rd.1 rd.2 w hw) hv hx hxv hdeg hb

theorem kaskada43_czerwona {k : Nat} (h : BrakStopnia43 (k - 1)) (hk : 1 ≤ k) {red : Nat → Nat → Bool} (hs : Symm red)
    {V : List Nat} (hV : V.Nodup) (hl : V.length = 43) {v x : Nat} (hv : v ∈ V) (hx : x ∈ V) (hxv : x ≠ v)
    (hdeg : (redNbhd red V v).length = k) (hr : red v x = true) : ¬ Dobry (flip red v x) V :=
  kaskada_czerwona hs hV (fun r rs rd w hw e => h r rs V hV hl rd.1 rd.2 w hw (by omega)) hv hx hxv hdeg hr

/-- wersja dla K42 (stopień 23 przy wykluczonym 24): wszystkie niebieskie krawędzie przy v twarde -/
theorem kaskada42_23 (h24 : BrakStopnia42 24) {red : Nat → Nat → Bool} (hs : Symm red)
    {V : List Nat} (hV : V.Nodup) (hl : V.length = 42) {v x : Nat} (hv : v ∈ V) (hx : x ∈ V) (hxv : x ≠ v)
    (hdeg : (redNbhd red V v).length = 23) (hb : red v x = false) : ¬ Dobry (flip red v x) V :=
  kaskada_niebieska hs hV (fun r rs rd w hw => h24 r rs V hV hl rd.1 rd.2 w hw) hv hx hxv hdeg hb

/-- **most między warstwami 20 i 22**: po wykluczeniu stopni 23 i 24 w K43 każda krawędź między wierzchołkiem
    stopnia 20 a wierzchołkiem stopnia 22 jest twarda, niezależnie od koloru -/
theorem most_20_22 (h45 : Ramsey 4 5 25) (h23 : BrakStopnia43 23) {red : Nat → Nat → Bool} (hs : Symm red)
    {V : List Nat} (hV : V.Nodup) (hl : V.length = 43) {u w : Nat} (hu : u ∈ V) (hw : w ∈ V) (huw : u ≠ w)
    (du : (redNbhd red V u).length = 20) (dw : (redNbhd red V w).length = 22) : ¬ Dobry (flip red u w) V := by
  cases e : red u w
  · have hb : red w u = false := by rw [hs]; exact e
    rw [flip_comm]
    exact kaskada43_niebieska (k := 22) h23 hs hV hl hw hu huw dw hb
  · have h19 : BrakStopnia43 19 := brak_dopelnienie h45 h23
    exact kaskada43_czerwona (k := 20) h19 (by decide) hs hV hl hu hw (Ne.symm huw) du e

/-- **rozbicie na trzy warstwy**: po wykluczeniu stopni 23 i 24 w dobrym K43 każdy wierzchołek ma stopień 20, 21 albo 22 -/
theorem warstwy_20_22 (h45 : Ramsey 4 5 25) (h23 : BrakStopnia43 23) (h24 : BrakStopnia43 24) {red : Nat → Nat → Bool}
    (hs : Symm red) {V : List Nat} (hV : V.Nodup) (hl : V.length = 43) (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5)
    {v : Nat} (hv : v ∈ V) :
    (redNbhd red V v).length = 20 ∨ (redNbhd red V v).length = 21 ∨ (redNbhd red V v).length = 22 := by
  obtain ⟨d1, d2, _⟩ := stopnie43 h45 red hs V hV hl hr hb v hv
  have e1 : (redNbhd red V v).length = (V.filter (fun x => x != v && red v x)).length := rfl
  have n23 := h23 red hs V hV hl hr hb v hv
  have n24 := h24 red hs V hV hl hr hb v hv
  have n19 := brak_dopelnienie h45 h23 red hs V hV hl hr hb v hv
  have n18 := brak_dopelnienie h45 h24 red hs V hV hl hr hb v hv
  simp only [show 42 - 23 = 19 from rfl, show 42 - 24 = 18 from rfl] at n19 n18
  omega

end RamseyCore
