import RamseyCore.Redukcja43

/-!
  Parzystość zamyka przypadek stopnia 21 (obserwacja z notatek M. Machury w opracowaniu GPT, sprawdzona
  i sformalizowana przez Claude, 31.12.2026). Lean 4 core.

  * `suma_stopni_parzysta`: lemat o uściskach dłoni — suma czerwonych stopni po wierzchołkach jest parzysta.
  * `brak21`: jeśli w dobrym K43 nie ma czerwonych stopni 22, 23, 24, to (po zamianie kolorów) nie ma też 20, 19, 18,
    więc każdy wierzchołek ma stopień 21; suma 43·21 = 903 jest nieparzysta — sprzeczność. Zbiór „stopień 21” jest pusty
    z samej parzystości.
  * `redukcja_parzystosc`: R(5,5) ≤ 43 wynika z TRZECH zdań: brak stopnia 24 i 23 w K42 oraz brak stopnia 22 w K43.
-/

namespace RamseyCore

/-- długość filtra jako suma wskaźników -/
theorem dl_filtra (p : Nat → Bool) : ∀ L : List Nat, (L.filter p).length = (L.map (fun v => if p v then 1 else 0)).sum
  | [] => rfl
  | a :: L => by
    have ih := dl_filtra p L
    by_cases h : p a = true
    · simp [h, ih]; omega
    · simp [h, ih]

/-- stopień w liście z doklejonym x, dla v ≠ x -/
theorem stopien_cons (red : Nat → Nat → Bool) (x : Nat) (U : List Nat) {v : Nat} (hv : v ≠ x) :
    ((x :: U).filter (fun w => w != v && red v w)).length
      = (U.filter (fun w => w != v && red v w)).length + (if red v x then 1 else 0) := by
  have hxv : (x != v) = true := by simp [Ne.symm hv]
  by_cases h : red v x = true
  · simp [hxv, h]
  · simp [h]

theorem stopien_cons_sam (red : Nat → Nat → Bool) (x : Nat) (U : List Nat) :
    ((x :: U).filter (fun w => w != x && red x w)).length = (U.filter (fun w => w != x && red x w)).length := by
  simp

/-- suma po W stopni w x :: U rozkłada się na sumę stopni w U i liczbę czerwonych krawędzi do x -/
theorem suma_cons (red : Nat → Nat → Bool) (x : Nat) (U : List Nat) :
    ∀ W : List Nat, (∀ v ∈ W, v ≠ x) →
      (W.map (fun v => ((x :: U).filter (fun w => w != v && red v w)).length)).sum
        = (W.map (fun v => (U.filter (fun w => w != v && red v w)).length)).sum
          + (W.map (fun v => if red v x then 1 else 0)).sum
  | [] , _ => rfl
  | a :: W, h => by
    have ih := suma_cons red x U W (fun v hv => h v (List.mem_cons_of_mem a hv))
    simp only [List.map_cons, List.sum_cons]
    rw [stopien_cons red x U (h a (List.mem_cons_self ..)), ih]
    omega

/-- czerwony stopień x w U (x ∉ U) = liczba v ∈ U z czerwoną krawędzią v–x -/
theorem stopien_x (red : Nat → Nat → Bool) (hs : Symm red) (x : Nat) :
    ∀ U : List Nat, x ∉ U →
      (U.filter (fun w => w != x && red x w)).length = (U.map (fun v => if red v x then 1 else 0)).sum
  | [], _ => rfl
  | a :: U, h => by
    have hax : a ≠ x := fun e => h (e ▸ List.mem_cons_self ..)
    have ih := stopien_x red hs x U (fun hx => h (List.mem_cons_of_mem a hx))
    have hne : (a != x) = true := by simp [hax]
    by_cases hr : red a x = true
    · have hr' : red x a = true := by rw [hs]; exact hr
      simp [hne, hr, hr', ih]; omega
    · have hr' : red x a = false := by rw [hs]; simpa using hr
      simp [hr, hr', ih]

/-- **lemat o uściskach dłoni**: suma czerwonych stopni jest parzysta -/
theorem suma_stopni_parzysta (red : Nat → Nat → Bool) (hs : Symm red) :
    ∀ V : List Nat, V.Nodup → (V.map (fun v => (redNbhd red V v).length)).sum % 2 = 0
  | [], _ => rfl
  | x :: V, hn => by
    have hx : x ∉ V := (List.nodup_cons.mp hn).1
    have ih := suma_stopni_parzysta red hs V (List.nodup_cons.mp hn).2
    have hne : ∀ v ∈ V, v ≠ x := fun v hv e => hx (e ▸ hv)
    unfold redNbhd at ih ⊢
    simp only [List.map_cons, List.sum_cons]
    rw [stopien_cons_sam, suma_cons red x V V hne, stopien_x red hs x V hx]
    omega

theorem suma_stala_lista (f : Nat → Nat) (c : Nat) : ∀ V : List Nat, (∀ v ∈ V, f v = c) → (V.map f).sum = V.length * c
  | [], _ => by simp
  | a :: V, h => by
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    rw [h a (List.mem_cons_self ..), suma_stala_lista f c V (fun v hv => h v (List.mem_cons_of_mem a hv))]
    rw [Nat.succ_mul]; omega

/-- **parzystość zamyka stopień 21**: brak stopni 22, 23, 24 w dobrym K43 ⇒ brak stopnia 21 -/
theorem brak21 (h45 : Ramsey 4 5 25) (h22 : BrakStopnia43 22) (h23 : BrakStopnia43 23) (h24 : BrakStopnia43 24) :
    BrakStopnia43 21 := by
  intro red hs V hV hl hr hb _ _ _
  have hrc : ¬ HasRed (fun x y => !red x y) V 5 := fun h => hb (hasRed_compl h)
  have hbc : ¬ HasBlue (fun x y => !red x y) V 5 := fun h => hr (hasBlue_compl h)
  have wszystkie : ∀ w ∈ V, (redNbhd red V w).length = 21 := by
    intro w hw
    obtain ⟨d1, d2, d3⟩ := stopnie43 h45 red hs V hV hl hr hb w hw
    have e1 : (redNbhd red V w).length = (V.filter (fun x => x != w && red w x)).length := rfl
    have e2 : (blueNbhd red V w).length = (V.filter (fun x => x != w && !red w x)).length := rfl
    have hc : (redNbhd (fun x y => !red x y) V w).length = (blueNbhd red V w).length := by rw [redNbhd_compl]
    have : (redNbhd red V w).length = 21 ∨ (redNbhd red V w).length = 22 ∨ (redNbhd red V w).length = 23 ∨
        (redNbhd red V w).length = 24 ∨ (blueNbhd red V w).length = 22 ∨ (blueNbhd red V w).length = 23 ∨
        (blueNbhd red V w).length = 24 := by omega
    rcases this with h | h | h | h | h | h | h
    · exact h
    · exact absurd h (h22 red hs V hV hl hr hb w hw)
    · exact absurd h (h23 red hs V hV hl hr hb w hw)
    · exact absurd h (h24 red hs V hV hl hr hb w hw)
    · exact absurd (hc.trans h) (h22 _ (compl_symm hs) V hV hl hrc hbc w hw)
    · exact absurd (hc.trans h) (h23 _ (compl_symm hs) V hV hl hrc hbc w hw)
    · exact absurd (hc.trans h) (h24 _ (compl_symm hs) V hV hl hrc hbc w hw)
  have hp := suma_stopni_parzysta red hs V hV
  rw [suma_stala_lista _ 21 V wszystkie, hl] at hp
  exact absurd hp (by decide)

/-- **R(5,5) ≤ 43 z trzech zdań**: brak stopnia 24 i 23 w K42, brak stopnia 22 w K43 (stopień 21 zamyka parzystość) -/
theorem redukcja_parzystosc (h45 : Ramsey 4 5 25)
    (h22 : BrakStopnia43 22) (h23 : BrakStopnia42 23) (h24 : BrakStopnia42 24) : Ramsey 5 5 43 :=
  redukcja42_43 h45
    (brak21 h45 h22 (brak42_do_43 h45 23 h23) (brak42_do_43 h45 24 h24)) h22 h23 h24

end RamseyCore
