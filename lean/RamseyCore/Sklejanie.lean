/-
  Sklejanie (Claude, 28.12.2026), Lean 4 core, bez Mathlib.
  „Ładunek zero = idealne sklejenie”: jeśli R(s,t+1) ≤ a i R(s+1,t) ≤ b, a kolorowanie a+b−1 wierzchołków
  nie ma czerwonej K_{s+1} ani niebieskiej K_{t+1}, to
    (1) każdy wierzchołek ma dokładnie a−1 czerwonych i b−1 niebieskich sąsiadów (wymuszona regularność),
    (2) czerwone sąsiedztwo każdego wierzchołka jest świadkiem R(s,t+1) > a−1,
        a niebieskie świadkiem R(s+1,t) > b−1 (sąsiedztwa są „ekstremalne”).
  Lemat (1) był dotąd ukryty w dowodzie `ramsey_step_parity`; tu jest nazwany i ponownie używany.
-/
import RamseyCore.Parity
namespace RamseyCore

/-- czerwone sąsiedztwo v w liście V -/
def redNbhd (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) : List Nat :=
  V.filter (fun x => x != v && red v x)

/-- niebieskie sąsiedztwo v w liście V -/
def blueNbhd (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) : List Nat :=
  V.filter (fun x => x != v && !red v x)

/-- (1) wymuszona regularność na granicy sumy -/
theorem forced_regular (s t a b : Nat) (ha1 : 1 ≤ a) (hb1 : 1 ≤ b)
    (ha : Ramsey s (t + 1) a) (hb : Ramsey (s + 1) t b)
    (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hn : V.length = a + b - 1)
    (hr : ¬ HasRed red V (s + 1)) (hbl : ¬ HasBlue red V (t + 1)) (v : Nat) (hv : v ∈ V) :
    (redNbhd red V v).length = a - 1 ∧ (blueNbhd red V v).length = b - 1 := by
  have h1 := red_degree_window s t a ha red hs V hV hr hbl v hv
  have h2 := blue_degree_window s t b hb red hs V hV hr hbl v hv
  have h3 := red_blue_split red V v
  have h4 := len_others V hV v hv
  unfold redNbhd blueNbhd
  omega

/-- czerwone sąsiedztwo nie ma czerwonej K_s ani niebieskiej K_{t+1} -/
theorem redNbhd_good (s t : Nat) (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat)
    (hr : ¬ HasRed red V (s + 1)) (hbl : ¬ HasBlue red V (t + 1)) (v : Nat) (hv : v ∈ V) :
    ¬ HasRed red (redNbhd red V v) s ∧ ¬ HasBlue red (redNbhd red V v) (t + 1) := by
  constructor
  · rintro ⟨S, hsub, hlen, hc⟩
    apply hr
    refine ⟨v :: S, ?_, by simp [hlen], extend_red red hs v S hc ?_ ?_⟩
    · intro x hx; simp at hx; rcases hx with rfl | hx
      · exact hv
      · exact sub_filter hsub x hx
    · intro hm; have := (List.mem_filter.mp (hsub v hm)).2; simp at this
    · intro x hx; have := (List.mem_filter.mp (hsub x hx)).2; simp at this; exact this.2
  · rintro ⟨S, hsub, hlen, hc⟩
    exact hbl ⟨S, sub_filter hsub, hlen, hc⟩

/-- niebieskie sąsiedztwo nie ma czerwonej K_{s+1} ani niebieskiej K_t -/
theorem blueNbhd_good (s t : Nat) (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat)
    (hr : ¬ HasRed red V (s + 1)) (hbl : ¬ HasBlue red V (t + 1)) (v : Nat) (hv : v ∈ V) :
    ¬ HasRed red (blueNbhd red V v) (s + 1) ∧ ¬ HasBlue red (blueNbhd red V v) t := by
  constructor
  · rintro ⟨S, hsub, hlen, hc⟩
    exact hr ⟨S, sub_filter hsub, hlen, hc⟩
  · rintro ⟨S, hsub, hlen, hc⟩
    apply hbl
    refine ⟨v :: S, ?_, by simp [hlen], extend_blue red hs v S hc ?_ ?_⟩
    · intro x hx; simp at hx; rcases hx with rfl | hx
      · exact hv
      · exact sub_filter hsub x hx
    · intro hm; have := (List.mem_filter.mp (hsub v hm)).2; simp at this
    · intro x hx; have := (List.mem_filter.mp (hsub x hx)).2; simp at this; exact this.2

/-- lista bez powtórzeń o długości m, na której kolorowanie nie ma ani czerwonej K_s, ani niebieskiej K_t,
    jest świadkiem, że Ramsey s t m nie zachodzi (R(s,t) > m) -/
theorem not_ramsey_of_witness (s t : Nat) (red : Nat → Nat → Bool) (hs : Symm red) (W : List Nat)
    (hW : W.Nodup) (h1 : ¬ HasRed red W s) (h2 : ¬ HasBlue red W t) :
    ¬ Ramsey s t W.length := by
  intro h
  rcases h red hs W hW (Nat.le_refl _) with h' | h'
  · exact h1 h'
  · exact h2 h'

/-- (2) „ładunek zero = idealne sklejenie”: na granicy sumy każde sąsiedztwo jest świadkiem ekstremalności -/
theorem perfect_gluing (s t a b : Nat) (ha1 : 1 ≤ a) (hb1 : 1 ≤ b)
    (ha : Ramsey s (t + 1) a) (hb : Ramsey (s + 1) t b)
    (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hn : V.length = a + b - 1)
    (hr : ¬ HasRed red V (s + 1)) (hbl : ¬ HasBlue red V (t + 1)) (v : Nat) (hv : v ∈ V) :
    (redNbhd red V v).length = a - 1 ∧ (blueNbhd red V v).length = b - 1 ∧
    ¬ Ramsey s (t + 1) (a - 1) ∧ ¬ Ramsey (s + 1) t (b - 1) := by
  obtain ⟨hra, hbb⟩ := forced_regular s t a b ha1 hb1 ha hb red hs V hV hn hr hbl v hv
  obtain ⟨g1, g2⟩ := redNbhd_good s t red hs V hr hbl v hv
  obtain ⟨g3, g4⟩ := blueNbhd_good s t red hs V hr hbl v hv
  refine ⟨hra, hbb, ?_, ?_⟩
  · rw [← hra]; exact not_ramsey_of_witness s (t + 1) red hs _ (nodup_filter _ V hV) g1 g2
  · rw [← hbb]; exact not_ramsey_of_witness (s + 1) t red hs _ (nodup_filter _ V hV) g3 g4

end RamseyCore

namespace RamseyCore

/-- przykład: każde kolorowanie 13 wierzchołków bez czerwonego trójkąta i bez niebieskiej K5
    (takie jak cyrkulant C13(1,5)) ma w każdym wierzchołku dokładnie 4 czerwonych i 8 niebieskich sąsiadów,
    a sąsiedztwa są świadkami R(2,5) > 4 i R(3,4) > 8 -/
theorem R35_crystal (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hn : V.length = 13) (hr : ¬ HasRed red V 3) (hbl : ¬ HasBlue red V 5) (v : Nat) (hv : v ∈ V) :
    (redNbhd red V v).length = 4 ∧ (blueNbhd red V v).length = 8 ∧
    ¬ Ramsey 2 5 4 ∧ ¬ Ramsey 3 4 8 :=
  perfect_gluing 2 4 5 9 (by omega) (by omega) (ramsey_two 4) R34_le_9 red hs V hV (by omega) hr hbl v hv

end RamseyCore
