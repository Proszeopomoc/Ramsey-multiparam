import RamseyCore.Goodman
import RamseyCore.Parity

/-!
  Dowody pośrednie o hipotetycznym (5,5)-kolorowaniu K43 (Claude, 29.12.2026), Lean 4 core.
  Jak w pracy nad problemem Skolema: łańcuch małych, sprawdzalnych lematów zawężających możliwości.

  * `stopnie43`: przy R(4,5) ≤ 25 każdy wierzchołek ma stopień czerwony w [18, 24] (i niebieski 42 − stopień).
  * `iloczyn_okno`: dla 18 ≤ r ≤ 24 jest 432 ≤ r(42 − r) ≤ 441.
  * `trojki43`: liczba niejednobarwnych trójek uporządkowanych T3 leży w [3·43·432, 3·43·441]
    (tożsamość Goodmana), czyli liczba jednobarwnych trójkątów C(43,3) − T3/6 leży w [2860, 3053].
-/
namespace RamseyCore

theorem stopnie43 (h45 : Ramsey 4 5 25) (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hn : V.length = 43) (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) (v : Nat) (hv : v ∈ V) :
    18 ≤ (V.filter (fun x => x != v && red v x)).length ∧ (V.filter (fun x => x != v && red v x)).length ≤ 24 ∧
    (V.filter (fun x => x != v && red v x)).length + (V.filter (fun x => x != v && !red v x)).length = 42 := by
  have h1 := red_degree_window 4 4 25 h45 red hs V hV hr hb v hv
  have h2 := blue_degree_window 4 4 25 (ramsey_symm 4 5 25 h45) red hs V hV hr hb v hv
  have h3 := red_blue_split red V v
  have h4 := len_others V hV v hv
  omega

theorem iloczyn_okno (r : Int) (h1 : 18 ≤ r) (h2 : r ≤ 24) : 432 ≤ r * (42 - r) ∧ r * (42 - r) ≤ 441 := by
  have : r = 18 ∨ r = 19 ∨ r = 20 ∨ r = 21 ∨ r = 22 ∨ r = 23 ∨ r = 24 := by omega
  rcases this with h | h | h | h | h | h | h <;> subst h <;> constructor <;> omega

theorem bne_symm (a b : Nat) : (a != b) = (b != a) := by
  rw [Bool.eq_iff_iff, bne_iff_ne, bne_iff_ne]; exact ⟨Ne.symm, Ne.symm⟩

/-- suma wskaźników po 0..n−1 = długość filtra listy 0..n−1 -/
theorem suma_wskaznikow (n : Nat) (p : Nat → Bool) :
    sumTo n (fun b => if p b then 1 else 0) = (((List.range n).filter p).length : Int) := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih =>
    simp only [sumTo, ih, List.range_succ, List.filter_append, List.length_append]
    cases h : p n <;> simp [h]

theorem rdegN_lista (red : Nat → Nat → Bool) (n a : Nat) :
    rdegN red n a = (((List.range n).filter (fun x => x != a && red a x)).length : Int) := by
  have e : (fun b => a != b && red a b) = (fun x => x != a && red a x) := by funext x; rw [bne_symm]
  show sumTo n (fun b => if (fun b => a != b && red a b) b then 1 else 0) = _
  rw [suma_wskaznikow, e]

theorem bdegN_lista (red : Nat → Nat → Bool) (n a : Nat) :
    bdegN red n a = (((List.range n).filter (fun x => x != a && !red a x)).length : Int) := by
  have e : (fun c => a != c && !red a c) = (fun x => x != a && !red a x) := by funext x; rw [bne_symm]
  show sumTo n (fun c => if (fun c => a != c && !red a c) c then 1 else 0) = _
  rw [suma_wskaznikow, e]

theorem sumTo_ge432 (n : Nat) (f : Nat → Int) (h : ∀ a, a < n → 432 ≤ f a) : (n : Int) * 432 ≤ sumTo n f := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih =>
    have e := h n (Nat.lt_succ_self n)
    have e2 := ih (fun a ha => h a (Nat.lt_succ_of_lt ha))
    simp only [sumTo]; omega

theorem sumTo_le441 (n : Nat) (f : Nat → Int) (h : ∀ a, a < n → f a ≤ 441) : sumTo n f ≤ (n : Int) * 441 := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih =>
    have e := h n (Nat.lt_succ_self n)
    have e2 := ih (fun a ha => h a (Nat.lt_succ_of_lt ha))
    simp only [sumTo]; omega

/-- (5,5)-dobre kolorowanie K43 (wierzchołki 0..42), przy R(4,5) ≤ 25: liczba niejednobarwnych trójek uporządkowanych
    leży w [3·43·432, 3·43·441]. -/
theorem trojki43 (h45 : Ramsey 4 5 25) (red : Nat → Nat → Bool) (hs : Symm red)
    (hr : ¬ HasRed red (List.range 43) 5) (hb : ¬ HasBlue red (List.range 43) 5) :
    3 * (43 * 432) ≤ T3 43 (M red) ∧ T3 43 (M red) ≤ 3 * (43 * 441) := by
  have hg := goodman 43 red hs
  have hloc : ∀ a, a < 43 → 432 ≤ rdegN red 43 a * bdegN red 43 a ∧ rdegN red 43 a * bdegN red 43 a ≤ 441 := by
    intro a ha
    have hv : a ∈ List.range 43 := List.mem_range.mpr ha
    obtain ⟨d1, d2, d3⟩ := stopnie43 h45 red hs (List.range 43) (List.nodup_range ..) (by simp) hr hb a hv
    rw [rdegN_lista, bdegN_lista]
    have hb' : (((List.range 43).filter (fun x => x != a && !red a x)).length : Int)
        = 42 - (((List.range 43).filter (fun x => x != a && red a x)).length : Int) := by omega
    rw [hb']
    exact iloczyn_okno _ (by omega) (by omega)
  have lo := sumTo_ge432 43 (fun a => rdegN red 43 a * bdegN red 43 a) (fun a ha => (hloc a ha).1)
  have hi := sumTo_le441 43 (fun a => rdegN red 43 a * bdegN red 43 a) (fun a ha => (hloc a ha).2)
  rw [hg]; constructor <;> omega

end RamseyCore
