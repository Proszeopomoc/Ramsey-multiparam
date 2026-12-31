import RamseyCore.Deficyt
import RamseyCore.Warstwy43
import RamseyCore.Luz

/-!
  Redukcja R(5,5) ≤ 43 do czterech typów wierzchołków (Claude, 31.12.2026), Lean 4 core.

  W hipotetycznym dobrym kolorowaniu K43 każdy wierzchołek ma czerwony stopień d ∈ [18, 24] i deficyty a + b = 6
  (`stopnie43`, `deficyt55_43`). Zamiana kolorów zamienia d na 42 − d. Każdy wierzchołek ma więc d ≥ 21 albo — po zamianie
  kolorów — d ≥ 22. Stąd (`redukcja43`): jeśli żadne dobre kolorowanie K43 nie ma wierzchołka czerwonego stopnia 21, 22, 23
  ani 24, to R(5,5) ≤ 43. Typy (a, b) = (3,3), (2,4), (1,5), (0,6): czerwone sąsiedztwo jest grafem (4,5) na 21–24
  wierzchołkach, a niebieskie grafem (5,4) na 21–18. Dla d = 24 czerwone sąsiedztwo należy do pełnego katalogu (4,5,24)
  (352 366 grafów, Angeltveit–McKay 2017), a każda niebieska krawędź przy v jest twarda (`twarda_niebieska_przy_pelnym_czerwonym`).
-/

namespace RamseyCore

/-- żadne dobre kolorowanie K43 nie ma wierzchołka czerwonego stopnia k -/
def BrakStopnia43 (k : Nat) : Prop :=
  ∀ red, Symm red → ∀ V : List Nat, V.Nodup → V.length = 43 → ¬ HasRed red V 5 → ¬ HasBlue red V 5 →
    ∀ v ∈ V, (redNbhd red V v).length ≠ k

theorem compl_symm {red : Nat → Nat → Bool} (hs : Symm red) : Symm (fun x y => !red x y) := by
  intro x y; simp [hs x y]

theorem hasRed_compl {red : Nat → Nat → Bool} {V : List Nat} {k : Nat} :
    HasRed (fun x y => !red x y) V k → HasBlue red V k := by
  rintro ⟨S, hsub, hlen, hn, hc⟩
  exact ⟨S, hsub, hlen, hn, fun x hx y hy hxy => by simpa using hc x hx y hy hxy⟩

theorem hasBlue_compl {red : Nat → Nat → Bool} {V : List Nat} {k : Nat} :
    HasBlue (fun x y => !red x y) V k → HasRed red V k := by
  rintro ⟨S, hsub, hlen, hn, hc⟩
  exact ⟨S, hsub, hlen, hn, fun x hx y hy hxy => by simpa using hc x hx y hy hxy⟩

theorem redNbhd_compl (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) :
    redNbhd (fun x y => !red x y) V v = blueNbhd red V v := rfl

/-- **Redukcja:** wykluczenie wierzchołków czerwonego stopnia 21–24 w K43 daje R(5,5) ≤ 43. -/
theorem redukcja43 (h45 : Ramsey 4 5 25)
    (h21 : BrakStopnia43 21) (h22 : BrakStopnia43 22) (h23 : BrakStopnia43 23) (h24 : BrakStopnia43 24) :
    Ramsey 5 5 43 := by
  intro red hs V hV hl
  apply Classical.byContradiction
  intro hno
  have hr : ¬ HasRed red V 5 := fun h => hno (Or.inl h)
  have hb : ¬ HasBlue red V 5 := fun h => hno (Or.inr h)
  -- pierwsze 43 wierzchołki
  let W := V.take 43
  have hWn : W.Nodup := List.Nodup.sublist (List.take_sublist 43 V) hV
  have hWl : W.length = 43 := by simp [W]; omega
  have hWV : ∀ x ∈ W, x ∈ V := fun x hx => List.mem_of_mem_take hx
  have hrW : ¬ HasRed red W 5 := fun h => hr (twarda_rosnie_red red W V hWV 5 h)
  have hbW : ¬ HasBlue red W 5 := fun h => hb (twarda_rosnie_blue red W V hWV 5 h)
  have hne : W ≠ [] := by intro h; rw [h] at hWl; simp at hWl
  obtain ⟨v, hv⟩ := List.exists_mem_of_ne_nil W hne
  obtain ⟨d1, d2, d3⟩ := stopnie43 h45 red hs W hWn hWl hrW hbW v hv
  have e1 : (redNbhd red W v).length = (W.filter (fun x => x != v && red v x)).length := rfl
  have e2 : (blueNbhd red W v).length = (W.filter (fun x => x != v && !red v x)).length := rfl
  by_cases hd : 21 ≤ (redNbhd red W v).length
  · have : (redNbhd red W v).length = 21 ∨ (redNbhd red W v).length = 22 ∨
        (redNbhd red W v).length = 23 ∨ (redNbhd red W v).length = 24 := by omega
    rcases this with h | h | h | h
    · exact h21 red hs W hWn hWl hrW hbW v hv h
    · exact h22 red hs W hWn hWl hrW hbW v hv h
    · exact h23 red hs W hWn hWl hrW hbW v hv h
    · exact h24 red hs W hWn hWl hrW hbW v hv h
  · -- po zamianie kolorów: czerwony stopień 42 − d ∈ [22, 24]
    have hrc : ¬ HasRed (fun x y => !red x y) W 5 := fun h => hbW (hasRed_compl h)
    have hbc : ¬ HasBlue (fun x y => !red x y) W 5 := fun h => hrW (hasBlue_compl h)
    have hc : (redNbhd (fun x y => !red x y) W v).length = (blueNbhd red W v).length := by rw [redNbhd_compl]
    have : (blueNbhd red W v).length = 22 ∨ (blueNbhd red W v).length = 23 ∨ (blueNbhd red W v).length = 24 := by
      omega
    rcases this with h | h | h
    · exact h22 _ (compl_symm hs) W hWn hWl hrc hbc v hv (hc.trans h)
    · exact h23 _ (compl_symm hs) W hWn hWl hrc hbc v hv (hc.trans h)
    · exact h24 _ (compl_symm hs) W hWn hWl hrc hbc v hv (hc.trans h)

end RamseyCore
