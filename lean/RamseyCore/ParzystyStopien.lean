import RamseyCore.Kaskada43

/-!
  Inżynieria wsteczna z pola (4,5) (pomysł M. Machury: odczytać dowód z tabeli, w której 43 jest wpisane; Claude, 1.01.2027).
  Oba pola mają karę 7, więc przy 25 wierzchołkach w (4,5) i 43 w (5,5) zapas wierzchołka jest ten sam: 6.
  W dowodach R(4,5) = 25 (McKay–Radziszowski 1995; Gauthier–Brown 2024) wystarczają wierzchołki parzystego stopnia,
  bo liczba wierzchołków jest nieparzysta. To samo działa dla 43 i usuwa z redukcji stopnie 21 ORAZ 23. Lean 4 core.
-/
namespace RamseyCore

theorem suma_nieparzystych (f : Nat → Nat) : ∀ V : List Nat, (∀ v ∈ V, f v % 2 = 1) → (V.map f).sum % 2 = V.length % 2
  | [], _ => rfl
  | a :: V, h => by
    have ih := suma_nieparzystych f V (fun v hv => h v (List.mem_cons_of_mem a hv))
    have ha := h a (List.mem_cons_self ..)
    simp only [List.map_cons, List.sum_cons, List.length_cons]; omega

/-- przy nieparzystej liczbie wierzchołków istnieje wierzchołek o parzystym czerwonym stopniu -/
theorem istnieje_parzysty (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup) (hl : V.length % 2 = 1) :
    ∃ v ∈ V, (redNbhd red V v).length % 2 = 0 := by
  apply Classical.byContradiction
  intro h
  have h' : ∀ v ∈ V, (redNbhd red V v).length % 2 = 1 := by
    intro v hv
    apply Classical.byContradiction
    intro hn
    exact h ⟨v, hv, by omega⟩
  have a := suma_nieparzystych _ V h'
  have b := suma_stopni_parzysta red hs V hV
  omega

/-- brak stopni 22 i 24 wyklucza KAŻDE dobre K43 -/
theorem brak_dobrego_K43 (h45 : Ramsey 4 5 25) (h22 : BrakStopnia43 22) (h24 : BrakStopnia43 24)
    (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup) (hl : V.length = 43)
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) : False := by
  have hrc : ¬ HasRed (fun x y => !red x y) V 5 := fun h => hb (hasRed_compl h)
  have hbc : ¬ HasBlue (fun x y => !red x y) V 5 := fun h => hr (hasBlue_compl h)
  obtain ⟨w, hw, hp⟩ := istnieje_parzysty red hs V hV (by omega)
  obtain ⟨d1, d2, d3⟩ := stopnie43 h45 red hs V hV hl hr hb w hw
  have e1 : (redNbhd red V w).length = (V.filter (fun x => x != w && red w x)).length := rfl
  have e2 : (blueNbhd red V w).length = (V.filter (fun x => x != w && !red w x)).length := rfl
  have hc : (redNbhd (fun x y => !red x y) V w).length = (blueNbhd red V w).length := by rw [redNbhd_compl]
  have : (redNbhd red V w).length = 22 ∨ (redNbhd red V w).length = 24 ∨
      (blueNbhd red V w).length = 22 ∨ (blueNbhd red V w).length = 24 := by omega
  rcases this with h | h | h | h
  · exact h22 red hs V hV hl hr hb w hw h
  · exact h24 red hs V hV hl hr hb w hw h
  · exact h22 _ (compl_symm hs) V hV hl hrc hbc w hw (hc.trans h)
  · exact h24 _ (compl_symm hs) V hV hl hrc hbc w hw (hc.trans h)

/-- **R(5,5) ≤ 43 z DWÓCH zdań**: w dobrym K43 nie ma wierzchołka o czerwonym stopniu 22 ani 24 -/
theorem redukcja_parzysty (h45 : Ramsey 4 5 25) (h22 : BrakStopnia43 22) (h24 : BrakStopnia43 24) : Ramsey 5 5 43 :=
  have F := brak_dobrego_K43 h45 h22 h24
  redukcja43 h45 (fun red hs V hV hl hr hb _ _ _ => F red hs V hV hl hr hb) h22
    (fun red hs V hV hl hr hb _ _ _ => F red hs V hV hl hr hb) h24

/-- wersja z przypadkiem II: zdanie o stopniu 23 (`Brak23Twardy`) nie jest już potrzebne -/
theorem redukcja_czworka_parzysta (h45 : Ramsey 4 5 25) (hII : PrzypadekII) (h22 : BrakStopnia43 22) : Ramsey 5 5 43 :=
  redukcja_parzysty h45 h22 (brak43_24_z_czworki h45 hII)

end RamseyCore
