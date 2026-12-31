import RamseyCore.ZeroLadunek

/-!
  Ładunek jako deficyt sklejania i twarde krawędzie na brzegu okna (Claude, 31.12.2026, na prośbę M. Machury), Lean 4 core.

  Dla wierzchołka `u` dobrego kolorowania (bez czerwonej K_{s+1} i niebieskiej K_{t+1}) z `R(s,t+1) ≤ a`, `R(s+1,t) ≤ b`:
  czerwony stopień `d < a`, niebieski `e < b` (`red_degree_window`, `blue_degree_window`). Deficyty `a − 1 − d` i `b − 1 − e`.
  * `deficyt_suma`: deficyty sumują się do `a + b − 1 − |V|`; dla `|V| = a + b − 1 − c` suma to dokładnie `c`
    (przy `a = R(s,t+1)`, `b = R(s+1,t)` i `|V| = R(s+1,t+1) − 1` to ładunek `c(s+1,t+1)`).
  * `twarda_niebieska_przy_pelnym_czerwonym`: niebieska krawędź przy wierzchołku z czerwonym deficytem 0 jest twarda
    (jej zmiana na czerwoną daje stopień `a`, czyli jednobarwną klikę).
  * `twarda_czerwona_przy_pelnym_niebieskim`: symetrycznie dla czerwonej krawędzi i niebieskiego deficytu 0.
  * `miekka_ma_deficyt`: krawędź miękka ma przy obu końcach dodatni deficyt po stronie, na którą przechodzi.
  Przy ładunku 0 oba deficyty są wszędzie zerowe (`forced_regular`), więc wszystkie krawędzie są twarde — to jest
  `zero_charge_frozen`; tu to samo działa wierzchołek po wierzchołku, dla dowolnego ładunku.
-/

namespace RamseyCore

theorem deficyt_suma (s t a b : Nat) (ha : Ramsey s (t + 1) a) (hb : Ramsey (s + 1) t b)
    (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (hV : V.Nodup)
    (hr : ¬ HasRed c V (s + 1)) (hbl : ¬ HasBlue c V (t + 1)) (u : Nat) (hu : u ∈ V) :
    (redNbhd c V u).length < a ∧ (blueNbhd c V u).length < b ∧
      (a - 1 - (redNbhd c V u).length) + (b - 1 - (blueNbhd c V u).length) + V.length + 1 = a + b := by
  have h1 := red_degree_window s t a ha c hs V hV hr hbl u hu
  have h2 := blue_degree_window s t b hb c hs V hV hr hbl u hu
  have h3 := red_blue_split c V u
  have h4 := len_others V hV u hu
  unfold redNbhd blueNbhd
  refine ⟨h1, h2, ?_⟩
  omega

/-- przy `|V| + 1 + k = a + b` deficyty w każdym wierzchołku sumują się do `k` (ładunek jako deficyt sklejania) -/
theorem deficyt_to_ladunek (s t a b k : Nat) (ha : Ramsey s (t + 1) a) (hb : Ramsey (s + 1) t b)
    (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (hV : V.Nodup) (hn : V.length + 1 + k = a + b)
    (hr : ¬ HasRed c V (s + 1)) (hbl : ¬ HasBlue c V (t + 1)) (u : Nat) (hu : u ∈ V) :
    (a - 1 - (redNbhd c V u).length) + (b - 1 - (blueNbhd c V u).length) = k := by
  have := (deficyt_suma s t a b ha hb c hs V hV hr hbl u hu).2.2
  omega

theorem bdeg_flip (c : Nat → Nat → Bool) (u v : Nat) (huv : u ≠ v) (V : List Nat) (hV : V.Nodup)
    (_hu : u ∈ V) (hv : v ∈ V) :
    (c u v = true → (blueNbhd (flip c u v) V u).length = (blueNbhd c V u).length + 1) ∧
    (c u v = false → (blueNbhd (flip c u v) V u).length + 1 = (blueNbhd c V u).length) := by
  obtain ⟨f1, f2⟩ := rdeg_flip c u v huv V hV hv
  have s1 := red_blue_split c V u
  have s2 := red_blue_split (flip c u v) V u
  unfold redNbhd at f1 f2
  unfold blueNbhd
  constructor
  · intro h; have := f1 h; omega
  · intro h; have := f2 h; omega

/-- niebieska krawędź przy wierzchołku o czerwonym deficycie 0 jest twarda -/
theorem twarda_niebieska_przy_pelnym_czerwonym (s t a : Nat) (ha : Ramsey s (t + 1) a)
    (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (hV : V.Nodup)
    (u v : Nat) (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v) (hblue : c u v = false)
    (hpelny : (redNbhd c V u).length + 1 = a) :
    HasRed (flip c u v) V (s + 1) ∨ HasBlue (flip c u v) V (t + 1) := by
  apply Classical.byContradiction
  intro hno
  have hr' : ¬ HasRed (flip c u v) V (s + 1) := fun h => hno (Or.inl h)
  have hb' : ¬ HasBlue (flip c u v) V (t + 1) := fun h => hno (Or.inr h)
  have w := red_degree_window s t a ha (flip c u v) (flip_symm hs u v) V hV hr' hb' u hu
  have f := (rdeg_flip c u v huv V hV hv).2 hblue
  unfold redNbhd at f hpelny
  omega

/-- czerwona krawędź przy wierzchołku o niebieskim deficycie 0 jest twarda -/
theorem twarda_czerwona_przy_pelnym_niebieskim (s t b : Nat) (hb : Ramsey (s + 1) t b)
    (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (hV : V.Nodup)
    (u v : Nat) (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v) (hred : c u v = true)
    (hpelny : (blueNbhd c V u).length + 1 = b) :
    HasRed (flip c u v) V (s + 1) ∨ HasBlue (flip c u v) V (t + 1) := by
  apply Classical.byContradiction
  intro hno
  have hr' : ¬ HasRed (flip c u v) V (s + 1) := fun h => hno (Or.inl h)
  have hb' : ¬ HasBlue (flip c u v) V (t + 1) := fun h => hno (Or.inr h)
  have w := blue_degree_window s t b hb (flip c u v) (flip_symm hs u v) V hV hr' hb' u hu
  have f := (bdeg_flip c u v huv V hV hu hv).1 hred
  unfold blueNbhd at f hpelny
  omega

/-- **krawędź miękka ma dodatni deficyt przy końcu** po stronie koloru, na który przechodzi
    (niebieska → czerwona: czerwony deficyt u ≥ 1; czerwona → niebieska: niebieski deficyt u ≥ 1) -/
theorem miekka_ma_deficyt (s t a b : Nat) (ha : Ramsey s (t + 1) a) (hb : Ramsey (s + 1) t b)
    (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (hV : V.Nodup)
    (hr : ¬ HasRed c V (s + 1)) (hbl : ¬ HasBlue c V (t + 1))
    (u v : Nat) (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v)
    (hm : ¬ HasRed (flip c u v) V (s + 1) ∧ ¬ HasBlue (flip c u v) V (t + 1)) :
    (c u v = false → (redNbhd c V u).length + 2 ≤ a) ∧ (c u v = true → (blueNbhd c V u).length + 2 ≤ b) := by
  have hw := deficyt_suma s t a b ha hb c hs V hV hr hbl u hu
  constructor
  · intro h
    apply Classical.byContradiction
    intro hlt
    have : (redNbhd c V u).length + 1 = a := by omega
    rcases twarda_niebieska_przy_pelnym_czerwonym s t a ha c hs V hV u v hu hv huv h this with h' | h'
    · exact hm.1 h'
    · exact hm.2 h'
  · intro h
    apply Classical.byContradiction
    intro hlt
    have : (blueNbhd c V u).length + 1 = b := by omega
    rcases twarda_czerwona_przy_pelnym_niebieskim s t b hb c hs V hV u v hu hv huv h this with h' | h'
    · exact hm.1 h'
    · exact hm.2 h'

/-- przykład (5,5): przy `R(4,5) = 25` w dobrym kolorowaniu 42 wierzchołków deficyty sumują się do 7 w każdym wierzchołku,
    a w kolorowaniu 43 wierzchołków do 6 -/
theorem deficyt55_42 (h45 : Ramsey 4 5 25) (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (hV : V.Nodup)
    (hn : V.length = 42) (hr : ¬ HasRed c V 5) (hbl : ¬ HasBlue c V 5) (u : Nat) (hu : u ∈ V) :
    (24 - (redNbhd c V u).length) + (24 - (blueNbhd c V u).length) = 7 :=
  deficyt_to_ladunek 4 4 25 25 7 h45 (ramsey_symm 4 5 25 h45) c hs V hV (by omega) hr hbl u hu

theorem deficyt55_43 (h45 : Ramsey 4 5 25) (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (hV : V.Nodup)
    (hn : V.length = 43) (hr : ¬ HasRed c V 5) (hbl : ¬ HasBlue c V 5) (u : Nat) (hu : u ∈ V) :
    (24 - (redNbhd c V u).length) + (24 - (blueNbhd c V u).length) = 6 :=
  deficyt_to_ladunek 4 4 25 25 6 h45 (ramsey_symm 4 5 25 h45) c hs V hV (by omega) hr hbl u hu

end RamseyCore
