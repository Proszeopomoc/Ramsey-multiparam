import RamseyCore.ZeroLadunek
import RamseyCore.DwieTwarde
import RamseyCore.Parzystosc
import RamseyCore.Warstwy43

/-!
  Zerowy ładunek ⇒ dobre kolorowanie brzegowe jest odizolowane na odległość ≥ 4 (Claude, 30.12.2026), Lean 4 core.
  Pomysły: luka „ani 2, ani 3” — GPT; parzystość i eskalacja — M. Machura; zapis i dowody — Claude.

  Założenia jak w `zero_charge_frozen`: R(s,t+1) ≤ a, R(s+1,t) ≤ b, |V| = a + b − 1 (ładunek zero przy R(s+1,t+1) = a + b).

  * `zero_charge_L2` (L2 = 0): przełożenie DWÓCH różnych krawędzi dobrego kolorowania brzegowego zawsze tworzy
    czerwoną K_{s+1} lub niebieską K_{t+1}. (Krawędzie przeciwnych kolorów: `dwie_twarde`; tego samego koloru:
    świadek pierwszego przełożenia przeżywa drugie.)
  * `zero_charge_parzysta`: dwa dobre kolorowania brzegowe na {0,…,n−1} różnią się na parzystej liczbie krawędzi
    (stopnie są wymuszone: `forced_regular`; parzystość: `odleglosc_parzysta`).
  Razem z `zero_charge_frozen` (L1 = 0): inne dobre kolorowanie brzegowe nie leży w odległości 1 ani 2
  (przełożenia), ani w żadnej nieparzystej odległości; zatem w odległości ≥ 4.
  Uwaga uczciwa: utożsamienie „kolorowanie w odległości 2 = dwa przełożenia” jest tu oczywiste, ale nie jest osobnym
  twierdzeniem Lean; L2 jest sformułowane w języku przełożeń, parzystość w języku liczby różniących się par.
-/

namespace RamseyCore

theorem red_z_flipu (c : Nat → Nat → Bool) (hs : Symm c) (u v : Nat) (hcu : c u v = true)
    (K : List Nat) (hK : RedClique (flip c u v) K) : RedClique c K := by
  refine ⟨hK.1, fun p hp q hq hpq => ?_⟩
  have h := hK.2 p hp q hq hpq
  by_cases e : (p = u ∧ q = v) ∨ (p = v ∧ q = u)
  · exfalso
    unfold flip at h
    rw [if_pos e] at h
    rcases e with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · rw [h1, h2, hcu] at h; exact Bool.noConfusion h
    · rw [h1, h2, hs v u, hcu] at h; exact Bool.noConfusion h
  · rw [flip_other e] at h; exact h

theorem blue_z_flipu (c : Nat → Nat → Bool) (hs : Symm c) (u v : Nat) (hcu : c u v = false)
    (K : List Nat) (hK : BlueClique (flip c u v) K) : BlueClique c K := by
  refine ⟨hK.1, fun p hp q hq hpq => ?_⟩
  have h := hK.2 p hp q hq hpq
  by_cases e : (p = u ∧ q = v) ∨ (p = v ∧ q = u)
  · exfalso
    unfold flip at h
    rw [if_pos e] at h
    rcases e with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · rw [h1, h2, hcu] at h; exact Bool.noConfusion h
    · rw [h1, h2, hs v u, hcu] at h; exact Bool.noConfusion h
  · rw [flip_other e] at h; exact h

/-- czerwona klika przeżywa przełożenie krawędzi, która w niej nie jest czerwona -/
theorem red_przezywa (g : Nat → Nat → Bool) (x y : Nat) (hxy : g x y = false) (hyx : g y x = false)
    (K : List Nat) (hK : RedClique g K) : RedClique (flip g x y) K := by
  refine ⟨hK.1, fun p hp q hq hpq => ?_⟩
  have h := hK.2 p hp q hq hpq
  have e : ¬ ((p = x ∧ q = y) ∨ (p = y ∧ q = x)) := by
    intro e
    rcases e with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · rw [h1, h2, hxy] at h; exact Bool.noConfusion h
    · rw [h1, h2, hyx] at h; exact Bool.noConfusion h
  rw [flip_other e]; exact h

theorem blue_przezywa (g : Nat → Nat → Bool) (x y : Nat) (hxy : g x y = true) (hyx : g y x = true)
    (K : List Nat) (hK : BlueClique g K) : BlueClique (flip g x y) K := by
  refine ⟨hK.1, fun p hp q hq hpq => ?_⟩
  have h := hK.2 p hp q hq hpq
  have e : ¬ ((p = x ∧ q = y) ∨ (p = y ∧ q = x)) := by
    intro e
    rcases e with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · rw [h1, h2, hxy] at h; exact Bool.noConfusion h
    · rw [h1, h2, hyx] at h; exact Bool.noConfusion h
  rw [flip_other e]; exact h

/-- przełożenia różnych krawędzi są przemienne -/
theorem flip_comm (c : Nat → Nat → Bool) (u v x y : Nat) (hne : ¬ ((x = u ∧ y = v) ∨ (x = v ∧ y = u))) :
    flip (flip c u v) x y = flip (flip c x y) u v := by
  funext p q
  unfold flip
  by_cases h1 : (p = x ∧ q = y) ∨ (p = y ∧ q = x)
  · by_cases h2 : (p = u ∧ q = v) ∨ (p = v ∧ q = u)
    · exfalso; omega
    · simp [h1, h2]
  · by_cases h2 : (p = u ∧ q = v) ∨ (p = v ∧ q = u)
    · simp [h1, h2]
    · simp [h1, h2]

/-- **L2 = 0 przy zerowym ładunku**: przełożenie dwóch różnych krawędzi psuje każde dobre kolorowanie brzegowe -/
theorem zero_charge_L2 (s t a b : Nat) (ha1 : 1 ≤ a) (hb1 : 1 ≤ b)
    (ha : Ramsey s (t + 1) a) (hb : Ramsey (s + 1) t b)
    (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (hV : V.Nodup) (hn : V.length = a + b - 1)
    (hr : ¬ HasRed c V (s + 1)) (hbl : ¬ HasBlue c V (t + 1))
    (u v x y : Nat) (hu : u ∈ V) (hv : v ∈ V) (hx : x ∈ V) (hy : y ∈ V) (huv : u ≠ v) (hxy : x ≠ y)
    (hne : ¬ ((x = u ∧ y = v) ∨ (x = v ∧ y = u))) :
    HasRed (flip (flip c u v) x y) V (s + 1) ∨ HasBlue (flip (flip c u v) x y) V (t + 1) := by
  have F1 := zero_charge_frozen s t a b ha1 hb1 ha hb c hs V hV hn hr hbl u v hu hv huv
  have F2 := zero_charge_frozen s t a b ha1 hb1 ha hb c hs V hV hn hr hbl x y hx hy hxy
  have hne' : ¬ ((y = u ∧ x = v) ∨ (y = v ∧ x = u)) := by omega
  have gxy : flip c u v x y = c x y := flip_other hne
  have gyx : flip c u v y x = c y x := flip_other hne'
  cases hcu : c u v <;> cases hcx : c x y
  · -- obie niebieskie: czerwony świadek pierwszego przełożenia przeżywa drugie
    have hR : HasRed (flip c u v) V (s + 1) := by
      rcases F1 with h | ⟨K, hKV, hKl, hKc⟩
      · exact h
      · exact (hbl ⟨K, hKV, hKl, blue_z_flipu c hs u v hcu K hKc⟩).elim
    obtain ⟨K, hKV, hKl, hKc⟩ := hR
    left
    exact ⟨K, hKV, hKl, red_przezywa _ x y (by rw [gxy, hcx]) (by rw [gyx, hs y x, hcx]) K hKc⟩
  · -- uv niebieska, xy czerwona
    have h1 : HasRed (flip c u v) V (s + 1) := by
      rcases F1 with h | ⟨K, hKV, hKl, hKc⟩
      · exact h
      · exact (hbl ⟨K, hKV, hKl, blue_z_flipu c hs u v hcu K hKc⟩).elim
    have h2 : HasBlue (flip c x y) V (t + 1) := by
      rcases F2 with ⟨K, hKV, hKl, hKc⟩ | h
      · exact (hr ⟨K, hKV, hKl, red_z_flipu c hs x y hcx K hKc⟩).elim
      · exact h
    have hd := dwie_twarde c hs V (s + 1) (t + 1) x y u v hr hbl hxy huv hcx hcu h2 h1
    have hne2 : ¬ ((u = x ∧ v = y) ∨ (u = y ∧ v = x)) := by omega
    rw [flip_comm c x y u v hne2] at hd
    exact hd
  · -- uv czerwona, xy niebieska
    have h1 : HasBlue (flip c u v) V (t + 1) := by
      rcases F1 with ⟨K, hKV, hKl, hKc⟩ | h
      · exact (hr ⟨K, hKV, hKl, red_z_flipu c hs u v hcu K hKc⟩).elim
      · exact h
    have h2 : HasRed (flip c x y) V (s + 1) := by
      rcases F2 with h | ⟨K, hKV, hKl, hKc⟩
      · exact h
      · exact (hbl ⟨K, hKV, hKl, blue_z_flipu c hs x y hcx K hKc⟩).elim
    exact dwie_twarde c hs V (s + 1) (t + 1) u v x y hr hbl huv hxy hcu hcx h1 h2
  · -- obie czerwone: niebieski świadek pierwszego przełożenia przeżywa drugie
    have hB : HasBlue (flip c u v) V (t + 1) := by
      rcases F1 with ⟨K, hKV, hKl, hKc⟩ | h
      · exact (hr ⟨K, hKV, hKl, red_z_flipu c hs u v hcu K hKc⟩).elim
      · exact h
    obtain ⟨K, hKV, hKl, hKc⟩ := hB
    right
    exact ⟨K, hKV, hKl, blue_przezywa _ x y (by rw [gxy, hcx]) (by rw [gyx, hs y x, hcx]) K hKc⟩

/-- **parzystość przy zerowym ładunku**: dwa dobre kolorowania brzegowe na {0,…,n−1} różnią się na parzystej
    liczbie krawędzi (liczba różniących się par uporządkowanych = 4k) -/
theorem zero_charge_parzysta (s t a b : Nat) (ha1 : 1 ≤ a) (hb1 : 1 ≤ b)
    (ha : Ramsey s (t + 1) a) (hb : Ramsey (s + 1) t b)
    (n : Nat) (hn : n = a + b - 1) (c d : Nat → Nat → Bool) (hc : Symm c) (hd : Symm d)
    (hrc : ¬ HasRed c (List.range n) (s + 1)) (hbc : ¬ HasBlue c (List.range n) (t + 1))
    (hrd : ¬ HasRed d (List.range n) (s + 1)) (hbd : ¬ HasBlue d (List.range n) (t + 1)) :
    ∃ k, sumTo n (fun p => sumTo n (fun q => zmiana c d p q)) = 4 * k := by
  apply odleglosc_parzysta n c d hc hd
  intro v hv
  have hvV : v ∈ List.range n := List.mem_range.mpr hv
  have hlen : (List.range n).length = a + b - 1 := by simp [hn]
  have e1 := (forced_regular s t a b ha1 hb1 ha hb c hc (List.range n) (List.nodup_range ..) hlen hrc hbc v hvV).1
  have e2 := (forced_regular s t a b ha1 hb1 ha hb d hd (List.range n) (List.nodup_range ..) hlen hrd hbd v hvV).1
  unfold redNbhd at e1 e2
  rw [rdegN_lista, rdegN_lista, e1, e2]

end RamseyCore
