import RamseyCore.Ext656
import RamseyCore.Czworka
import RamseyCore.Pokrycie

/-!
  β(B) ≤ 14 w znanym katalogu (5,5,42) i hipoteza C1 (Claude, 31.12.2026; pomiar: workflow `beta_B`, przebieg 53024956243). Lean 4 core.

  β(B) = największy podzbiór niebieskiego sąsiedztwa B bez czerwonej K4. Pomiar: β(B) ∈ {13, 14} dla wszystkich 27 552 wierzchołków
  656 grafów, choć granica R(4,4) − 1 = 17. Tu:
  * `brak k K` — przeszukiwanie: nie istnieje zbiór o ≤ k elementach trafiający każdą listę z K; `brak_ok` — jego poprawność (dowód);
  * `beta656` — **twierdzenie**: w każdym z 656 znanych kolorowań każde 15 wierzchołków niebieskiego sąsiedztwa dowolnego wierzchołka
    zawiera czerwoną K4 (sprawdzenie `native_decide` po wszystkich 656 · 42 wierzchołkach);
  * `HipotezaC1` — **otwarte zdanie** (nie twierdzenie): to samo w każdym dobrym K42. `beta656` mówi, że zachodzi ono w znanym katalogu.
-/

namespace RamseyCore

open RamseyCore.Ext656 (cat)

/-- nie istnieje zbiór o co najwyżej k elementach, który trafia każdą listę z K -/
def brak : Nat → List (List Nat) → Bool
  | _, [] => false
  | 0, _ :: _ => true
  | k + 1, m :: K => m.all (fun b => brak k ((m :: K).filter (fun c => !c.contains b)))

/-- **poprawność przeszukiwania**: brak k K = true ⇒ każdy H z |H| ≤ k omija pewną listę z K -/
theorem brak_ok : ∀ (k : Nat) (K : List (List Nat)), brak k K = true →
    ∀ H : List Nat, H.length ≤ k → ∃ c ∈ K, ∀ x ∈ c, x ∉ H
  | _, [], h => by simp [brak] at h
  | 0, m :: K, _ => by
    intro H hH
    have : H = [] := List.eq_nil_of_length_eq_zero (by omega)
    subst this
    exact ⟨m, List.mem_cons_self .., fun _ _ h => by simp at h⟩
  | k + 1, m :: K, h => by
    intro H hH
    by_cases hm : ∀ x ∈ m, x ∉ H
    · exact ⟨m, List.mem_cons_self .., hm⟩
    · have hb : ∃ b ∈ m, b ∈ H := by
        apply Classical.byContradiction; intro hn
        exact hm (fun x hx hxH => hn ⟨x, hx, hxH⟩)
      obtain ⟨b, hbm, hbH⟩ := hb
      have hall := List.all_eq_true.mp (by simpa [brak] using h) b hbm
      have hlen : (H.erase b).length ≤ k := by rw [List.length_erase_of_mem hbH]; omega
      obtain ⟨c, hcK, hc⟩ := brak_ok k _ hall (H.erase b) hlen
      have hcK' := List.mem_filter.mp hcK
      have hbc : b ∉ c := by simpa using hcK'.2
      refine ⟨c, hcK'.1, fun x hx hxH => hc x hx ?_⟩
      exact (List.mem_erase_of_ne (fun (e : x = b) => hbc (e ▸ hx))).mpr hxH

/-- wszystkie k-elementowe podlisty -/
def kombi : Nat → List Nat → List (List Nat)
  | 0, _ => [[]]
  | _ + 1, [] => []
  | k + 1, a :: L => (kombi k L).map (a :: ·) ++ kombi (k + 1) L

theorem kombi_sub : ∀ (k : Nat) (L c : List Nat), c ∈ kombi k L → c.Sublist L ∧ c.length = k
  | 0, _, c, h => by simp [kombi] at h; subst h; simp
  | _ + 1, [], c, h => by simp [kombi] at h
  | k + 1, a :: L, c, h => by
    simp only [kombi, List.mem_append, List.mem_map] at h
    rcases h with ⟨d, hd, rfl⟩ | h
    · obtain ⟨h1, h2⟩ := kombi_sub k L d hd
      exact ⟨h1.cons_cons a, by simp [h2]⟩
    · obtain ⟨h1, h2⟩ := kombi_sub (k + 1) L c h
      exact ⟨h1.cons a, h2⟩

/-- czy lista jest czerwoną kliką (sprawdzenie par) -/
def czerwonaB (col : Nat → Nat → Bool) (c : List Nat) : Bool :=
  c.all (fun x => c.all (fun y => x == y || col x y))

theorem czerwonaB_ok {col : Nat → Nat → Bool} {c : List Nat} (hn : c.Nodup) (h : czerwonaB col c = true) :
    RedClique col c := by
  refine ⟨hn, fun x hx y hy hxy => ?_⟩
  have := List.all_eq_true.mp (List.all_eq_true.mp h x hx) y hy
  simpa [hxy] using this

/-- niebieskie sąsiedztwo v w kolorowaniu katalogu -/
def blueB (k v : Nat) : List Nat := (List.range 42).filter (fun x => x != v && !cat k v x)

def k4B (k v : Nat) : List (List Nat) := (kombi 4 (blueB k v)).filter (czerwonaB (cat k))

/-- sprawdzenie dla wierzchołka: żaden zbiór |B| − 15 wierzchołków nie trafia wszystkich czerwonych K4 w B -/
def betaOK (k v : Nat) : Bool := brak ((blueB k v).length - 15) (k4B k v)

theorem beta_wszystkie : (List.range 656).all (fun k => (List.range 42).all (fun v => betaOK k v)) = true := by
  native_decide

theorem dl_filtra_w (B S : List Nat) (hB : B.Nodup) (hS : S.Nodup) (hSB : ∀ x ∈ S, x ∈ B) :
    (B.filter (fun y => decide (y ∈ S))).length = S.length := by
  have h1 := dl_podzbioru (B.filter (fun y => decide (y ∈ S))) S (hB.sublist List.filter_sublist)
    (fun y hy => of_decide_eq_true (List.mem_filter.mp hy).2)
  have h2 := dl_podzbioru S (B.filter (fun y => decide (y ∈ S))) hS
    (fun y hy => List.mem_filter.mpr ⟨hSB y hy, by simpa using hy⟩)
  omega

/-- **twierdzenie o znanym katalogu**: w każdym z 656 kolorowań każde 15 wierzchołków niebieskiego sąsiedztwa
    dowolnego wierzchołka zawiera czerwoną K4, czyli β(B) ≤ 14 -/
theorem beta656 {k v : Nat} (hk : k < 656) (hv : v < 42) {S : List Nat} (hS : S.Nodup)
    (hSB : ∀ x ∈ S, x ∈ blueB k v) (hl : S.length = 15) : HasRed (cat k) S 4 := by
  have hok : betaOK k v = true :=
    List.all_eq_true.mp (List.all_eq_true.mp beta_wszystkie k (List.mem_range.mpr hk)) v (List.mem_range.mpr hv)
  have hBn : (blueB k v).Nodup := (List.nodup_range).sublist List.filter_sublist
  let H := (blueB k v).filter (fun y => !decide (y ∈ S))
  have hsplit : ((blueB k v).filter (fun y => decide (y ∈ S))).length + H.length = (blueB k v).length :=
    dl_podzial _ _
  have hin := dl_filtra_w (blueB k v) S hBn hS hSB
  have hHl : H.length ≤ (blueB k v).length - 15 := by omega
  obtain ⟨c, hcK, hc⟩ := brak_ok _ _ hok H hHl
  have hcK' := List.mem_filter.mp hcK
  obtain ⟨hsub, hcl⟩ := kombi_sub 4 _ c hcK'.1
  have hcS : ∀ x ∈ c, x ∈ S := by
    intro x hx
    apply Classical.byContradiction; intro hxS
    exact hc x hx (List.mem_filter.mpr ⟨hsub.subset hx, by simpa using hxS⟩)
  exact ⟨c, hcS, hcl, czerwonaB_ok (hBn.sublist hsub) hcK'.2⟩

/-- **hipoteza C1 (otwarta, nie twierdzenie)**: w każdym dobrym K42 każde 15 wierzchołków niebieskiego sąsiedztwa
    dowolnego wierzchołka zawiera czerwoną K4 (β(B) ≤ 14; brak grafu (4,4) na ≥ 15 wierzchołkach w B).
    `beta656` dowodzi jej dla 656 znanych kolorowań. -/
def HipotezaC1 : Prop :=
  ∀ red, Symm red → ∀ V : List Nat, V.Nodup → V.length = 42 → ¬ HasRed red V 5 → ¬ HasBlue red V 5 →
    ∀ v ∈ V, ∀ S : List Nat, S.Nodup → (∀ x ∈ S, x ∈ V ∧ x ≠ v ∧ red v x = false) → S.length = 15 → HasRed red S 4

end RamseyCore
