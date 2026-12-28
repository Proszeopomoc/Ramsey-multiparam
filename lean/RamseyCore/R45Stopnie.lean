import RamseyCore.Exact

/-!
  Przenoszenie R(4,5) ≤ 25 do Lean, krok 1 (Claude, 28.12.2026). Plan: lean/PLAN_R45.md.

  Redukcja stopni, jak u Gauthiera–Browna (ITP 2024, arXiv:2404.01761), §3:
  w kolorowaniu 25 wierzchołków bez czerwonej K4 i bez niebieskiej K5
  * czerwone sąsiedztwo wierzchołka jest (3,5)-dobre, więc ma < 14 wierzchołków,
  * niebieskie sąsiedztwo jest (4,4)-dobre, więc ma < 18 wierzchołków,
  zatem czerwony stopień leży w [7, 13]. Suma stopni jest parzysta (lemat o uściskach dłoni),
  a 25 jest nieparzyste, więc któryś wierzchołek ma stopień parzysty: 8, 10 albo 12.

  Wynik: R(4,5) ≤ 25 wynika z trzech zdań `NoGlue 8`, `NoGlue 10`, `NoGlue 12`
  (każde mówi: nie da się mieć wierzchołka o czerwonym stopniu d). Te trzy zdania to
  część obliczeniowa (sklejanie grafów (3,5,d) z (4,4,24−d)), robiona w kolejnych krokach.
-/

namespace RamseyCore

/-- nie istnieje dobre kolorowanie 25 wierzchołków z wierzchołkiem o czerwonym stopniu d -/
def NoGlue (d : Nat) : Prop :=
  ∀ red, Symm red → ∀ V : List Nat, V.Nodup → V.length = 25 →
    ∀ v ∈ V, rdeg red V v = d → HasRed red V 4 ∨ HasBlue red V 5

/-- jeśli wszystkie stopnie na liście M są nieparzyste, suma stopni ma parzystość długości M -/
theorem sumDeg_odd (red : Nat → Nat → Bool) (L M : List Nat)
    (h : ∀ v ∈ M, rdeg red L v % 2 = 1) : sumDeg red L M % 2 = M.length % 2 := by
  induction M with
  | nil => simp [sumDeg]
  | cons v M ih =>
    have hv := h v (by simp)
    have hM := ih (fun x hx => h x (by simp [hx]))
    simp only [sumDeg, List.length_cons]
    omega

/-- okno stopni: czerwony stopień każdego wierzchołka leży w [7, 13] -/
theorem R45_degree_window (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hl : V.length = 25) (hr : ¬ HasRed red V 4) (hb : ¬ HasBlue red V 5) (v : Nat) (hv : v ∈ V) :
    7 ≤ rdeg red V v ∧ rdeg red V v ≤ 13 := by
  have h1 := red_degree_window 3 4 14 R35_eq_14.1 red hs V hV hr hb v hv
  have h2 := blue_degree_window 3 4 18 R44_eq_18.1 red hs V hV hr hb v hv
  have h3 := red_blue_split red V v
  have h4 := len_others V hV v hv
  unfold rdeg; omega

/-- któryś wierzchołek ma czerwony stopień 8, 10 albo 12 -/
theorem R45_even_vertex (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hl : V.length = 25) (hr : ¬ HasRed red V 4) (hb : ¬ HasBlue red V 5) :
    ∃ v ∈ V, rdeg red V v = 8 ∨ rdeg red V v = 10 ∨ rdeg red V v = 12 := by
  apply Classical.byContradiction
  intro hne
  have hodd : ∀ v ∈ V, rdeg red V v % 2 = 1 := by
    intro v hv
    have hw := R45_degree_window red hs V hV hl hr hb v hv
    have : ¬ (rdeg red V v = 8 ∨ rdeg red V v = 10 ∨ rdeg red V v = 12) :=
      fun h => hne ⟨v, hv, h⟩
    omega
  obtain ⟨e, he⟩ := handshake red hs V
  have := sumDeg_odd red V V hodd
  omega

/-- redukcja: trzy przypadki sklejania dają R(4,5) ≤ 25 -/
theorem R45_of_noGlue (h8 : NoGlue 8) (h10 : NoGlue 10) (h12 : NoGlue 12) : Ramsey 4 5 25 := by
  intro red hs V hV hlen
  apply Classical.byContradiction
  intro hno
  have hr : ¬ HasRed red V 4 := fun h => hno (Or.inl h)
  have hb : ¬ HasBlue red V 5 := fun h => hno (Or.inr h)
  -- wybieramy 25 wierzchołków z V
  let W := V.take 25
  have hW : W.Nodup := List.Nodup.sublist (List.take_sublist _ _) hV
  have hWl : W.length = 25 := by simp [W]; omega
  have hsub : ∀ x ∈ W, x ∈ V := fun x hx => List.mem_of_mem_take hx
  have hrW : ¬ HasRed red W 4 := fun ⟨S, hS, h1, h2⟩ => hr ⟨S, fun x hx => hsub x (hS x hx), h1, h2⟩
  have hbW : ¬ HasBlue red W 5 := fun ⟨S, hS, h1, h2⟩ => hb ⟨S, fun x hx => hsub x (hS x hx), h1, h2⟩
  obtain ⟨v, hv, hd⟩ := R45_even_vertex red hs W hW hWl hrW hbW
  rcases hd with hd | hd | hd
  · exact (h8 red hs W hW hWl v hv hd).elim hrW hbW
  · exact (h10 red hs W hW hWl v hv hd).elim hrW hbW
  · exact (h12 red hs W hW hWl v hv hd).elim hrW hbW

end RamseyCore
