import RamseyCore.ZeroLadunek

/-!
  Krawędzie miękkie (Claude, 29.12.2026), Lean 4 core.

  Kolorowanie `c` zbioru `V` jest dobre: brak czerwonej K_S i niebieskiej K_T. Krawędź czerwona {u,v} jest **miękka**,
  gdy po jej przełożeniu (`flip`) nadal nie ma niebieskiej K_T (czerwona K_S nie może powstać, bo czerwonych ubywa).

  `wspNieb c V u v` = wspólne niebieskie sąsiedztwo u i v w V (bez u, v).

  * `twarda_z_kliki`: niebieska K_{T−2} we wspólnym niebieskim sąsiedztwie ⇒ po przełożeniu jest niebieska K_T.
  * `klika_z_twardej`: po przełożeniu jest niebieska K_T ⇒ we wspólnym niebieskim sąsiedztwie jest niebieska K_{T−2}.
  * `miekka_iff`: krawędź czerwona jest miękka ⇔ wspólne niebieskie sąsiedztwo nie ma niebieskiej K_{T−2}
    (czyli jest dobrym kolorowaniem rodziny wewnętrznej (S, T−2)).
  * `twarda_z_ramseya`: jeśli R(S, T−2) ≤ m i wspólne niebieskie sąsiedztwo ma ≥ m wierzchołków, krawędź jest twarda.
  Analogicznie dla krawędzi niebieskich przez zamianę kolorów.
-/

namespace RamseyCore

/-- wspólne niebieskie sąsiedztwo u i v w V -/
def wspNieb (c : Nat → Nat → Bool) (V : List Nat) (u v : Nat) : List Nat :=
  V.filter (fun x => x != u && x != v && !c u x && !c v x)

theorem mem_wspNieb {c : Nat → Nat → Bool} {V : List Nat} {u v x : Nat} :
    x ∈ wspNieb c V u v ↔ x ∈ V ∧ x ≠ u ∧ x ≠ v ∧ c u x = false ∧ c v x = false := by
  unfold wspNieb; simp [List.mem_filter, and_assoc]

theorem flip_other {c : Nat → Nat → Bool} {u v x y : Nat} (h : ¬ ((x = u ∧ y = v) ∨ (x = v ∧ y = u))) :
    flip c u v x y = c x y := by unfold flip; rw [if_neg h]

/-- niebieska K_{T−2} we wspólnym niebieskim sąsiedztwie czerwonej krawędzi ⇒ po przełożeniu niebieska K_T -/
theorem twarda_z_kliki (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (u v : Nat)
    (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v) (hred : c u v = true) (k : Nat)
    (hK : HasBlue c (wspNieb c V u v) k) : HasBlue (flip c u v) V (k + 2) := by
  obtain ⟨K, hKsub, hKlen, hKnd, hKbl⟩ := hK
  have hmem : ∀ x ∈ K, x ∈ V ∧ x ≠ u ∧ x ≠ v ∧ c u x = false ∧ c v x = false :=
    fun x hx => mem_wspNieb.mp (hKsub x hx)
  refine ⟨u :: v :: K, ?_, by simp [hKlen], ?_, ?_⟩
  · intro x hx
    simp only [List.mem_cons] at hx
    rcases hx with h | h | h
    · rw [h]; exact hu
    · rw [h]; exact hv
    · exact (hmem x h).1
  · refine List.nodup_cons.mpr ⟨?_, List.nodup_cons.mpr ⟨?_, hKnd⟩⟩
    · intro h
      simp only [List.mem_cons] at h
      rcases h with h | h
      · exact huv h
      · exact (hmem u h).2.1 rfl
    · intro h; exact (hmem v h).2.2.1 rfl
  · intro x hx y hy hxy
    simp only [List.mem_cons] at hx hy
    have hvu : c v u = true := by rw [hs]; exact hred
    rcases hx with rfl | rfl | hx <;> rcases hy with rfl | rfl | hy
    · exact absurd rfl hxy
    · simp [flip, hred]
    · obtain ⟨_, hyu, hyv, h1, _⟩ := hmem y hy
      rw [flip_other (by omega)]; exact h1
    · simp [flip, hvu]
    · exact absurd rfl hxy
    · obtain ⟨_, hyu, hyv, _, h2⟩ := hmem y hy
      rw [flip_other (by omega)]; exact h2
    · obtain ⟨_, hxu, hxv, h1, _⟩ := hmem x hx
      rw [flip_other (by omega), hs]; exact h1
    · obtain ⟨_, hxu, hxv, _, h2⟩ := hmem x hx
      rw [flip_other (by omega), hs]; exact h2
    · obtain ⟨_, hxu, hxv, _, _⟩ := hmem x hx
      rw [flip_other (by omega)]
      exact hKbl x hx y hy hxy

/-- Ramsey ⇒ duże wspólne niebieskie sąsiedztwo czyni krawędź twardą -/
theorem twarda_z_ramseya (S k m : Nat) (hR : Ramsey S k m) (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat)
    (hV : V.Nodup) (hgood : ¬ HasRed c V S) (u v : Nat) (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v)
    (hred : c u v = true) (hm : m ≤ (wspNieb c V u v).length) : HasBlue (flip c u v) V (k + 2) := by
  have hW : (wspNieb c V u v).Nodup := nodup_filter _ _ hV
  rcases hR c hs (wspNieb c V u v) hW hm with hr | hb
  · exfalso; apply hgood
    obtain ⟨K, hsub, hl, hc⟩ := hr
    exact ⟨K, fun x hx => (mem_wspNieb.mp (hsub x hx)).1, hl, hc⟩
  · exact twarda_z_kliki c hs V u v hu hv huv hred k hb

/-- element listy po usunięciu y: różny od y (przy braku powtórzeń) i należy do listy -/
theorem mem_erase_nd : ∀ {L : List Nat} {x y : Nat}, L.Nodup → x ∈ L.erase y → x ≠ y ∧ x ∈ L
  | [], _, _, _, h => by simp at h
  | a :: L, x, y, hnd, h => by
    rw [List.nodup_cons] at hnd
    by_cases hay : a = y
    · subst hay
      simp only [List.erase_cons_head] at h
      exact ⟨fun hxy => hnd.1 (hxy ▸ h), List.mem_cons_of_mem _ h⟩
    · have hb : (a == y) = false := by simpa using hay
      simp [List.erase_cons, hay, hb] at h
      rcases h with h | h
      · exact ⟨by rw [h]; exact hay, by rw [h]; simp⟩
      · obtain ⟨h1, h2⟩ := mem_erase_nd hnd.2 h
        exact ⟨h1, List.mem_cons_of_mem _ h2⟩

theorem len_erase_mem {x : Nat} {L : List Nat} (h : x ∈ L) : (L.erase x).length + 1 = L.length := by
  have := List.length_erase_of_mem h; have : 0 < L.length := List.length_pos_of_mem h; omega

/-- po przełożeniu czerwonej krawędzi powstała niebieska K_{k+2}, a przed nie było niebieskiej K_{k+2}
    ⇒ we wspólnym niebieskim sąsiedztwie była niebieska K_k -/
theorem klika_z_twardej (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (u v : Nat) (huv : u ≠ v)
    (hred : c u v = true) (k : Nat) (hnot : ¬ HasBlue c V (k + 2))
    (hfl : HasBlue (flip c u v) V (k + 2)) : HasBlue c (wspNieb c V u v) k := by
  obtain ⟨Q, hQsub, hQlen, hQnd, hQbl⟩ := hfl
  by_cases hboth : u ∈ Q ∧ v ∈ Q
  · obtain ⟨huQ, hvQ⟩ := hboth
    have hvQ' : v ∈ Q.erase u := (List.mem_erase_of_ne (fun h => huv h.symm)).mpr hvQ
    have hnd1 : (Q.erase u).Nodup := hQnd.sublist (List.erase_sublist)
    have hKnd : ((Q.erase u).erase v).Nodup := hnd1.sublist (List.erase_sublist)
    have hlen : ((Q.erase u).erase v).length = k := by
      have a := len_erase_mem huQ; have b := len_erase_mem hvQ'; omega
    have hKmem : ∀ x ∈ (Q.erase u).erase v, x ∈ Q ∧ x ≠ u ∧ x ≠ v := by
      intro x hx
      obtain ⟨hxv, hx2⟩ := mem_erase_nd hnd1 hx
      obtain ⟨hxu, hx3⟩ := mem_erase_nd hQnd hx2
      exact ⟨hx3, hxu, hxv⟩
    refine ⟨(Q.erase u).erase v, ?_, hlen, hKnd, ?_⟩
    · intro x hx
      obtain ⟨hxQ, hxu, hxv⟩ := hKmem x hx
      have e1 := hQbl u huQ x hxQ (fun h => hxu h.symm)
      have e2 := hQbl v hvQ x hxQ (fun h => hxv h.symm)
      rw [flip_other (by omega)] at e1
      rw [flip_other (by omega)] at e2
      exact mem_wspNieb.mpr ⟨hQsub x hxQ, hxu, hxv, e1, e2⟩
    · intro x hx y hy hxy
      obtain ⟨hxQ, hxu, hxv⟩ := hKmem x hx
      obtain ⟨hyQ, _, _⟩ := hKmem y hy
      have := hQbl x hxQ y hyQ hxy
      rwa [flip_other (by omega)] at this
  · exfalso; apply hnot
    refine ⟨Q, hQsub, hQlen, hQnd, ?_⟩
    intro x hx y hy hxy
    have := hQbl x hx y hy hxy
    have hne : ¬ ((x = u ∧ y = v) ∨ (x = v ∧ y = u)) := by
      intro h
      rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
      · exact hboth ⟨h1 ▸ hx, h2 ▸ hy⟩
      · exact hboth ⟨h2 ▸ hy, h1 ▸ hx⟩
    rwa [flip_other hne] at this

/-- charakteryzacja: czerwona krawędź dobrego kolorowania jest miękka (przełożenie nie tworzy niebieskiej K_{k+2})
    ⇔ wspólne niebieskie sąsiedztwo nie zawiera niebieskiej K_k -/
theorem miekka_iff (c : Nat → Nat → Bool) (hs : Symm c) (V : List Nat) (u v : Nat) (hu : u ∈ V) (hv : v ∈ V)
    (huv : u ≠ v) (hred : c u v = true) (k : Nat) (hnot : ¬ HasBlue c V (k + 2)) :
    ¬ HasBlue (flip c u v) V (k + 2) ↔ ¬ HasBlue c (wspNieb c V u v) k :=
  ⟨fun h hk => h (twarda_z_kliki c hs V u v hu hv huv hred k hk),
   fun h hf => h (klika_z_twardej c hs V u v huv hred k hnot hf)⟩

end RamseyCore
