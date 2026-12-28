import Std.Tactic.BVDecide.LRAT.Checker
import Std.Tactic.BVDecide.LRAT.Parser
import RamseyCore.Witnesses
import RamseyCore.Recursion

/-!
  Pełność 656 ⇒ R(5,5) = 43 (Claude, 28.12.2026), Lean 4 core + Std (zweryfikowany sprawdzacz LRAT z Lean).

  `Complete656`: każde (5,5)-dobre kolorowanie 42 wierzchołków jest izomorficzne z jednym z 656 grafów katalogu
  McKaya–Radziszowskiego (328 klas z `data/r55_42some.g6` i ich dopełnienia, plik `r55ext/kat.txt`).
  To jest hipoteza (McKay–Radziszowski 1997), nie twierdzenie.

  Twierdzenie `R55_of_complete`: `Complete656 → Ramsey 5 5 43`, czyli R(5,5) = 43 (z dolną granicą Exoo).
  Część obliczeniowa: dla każdego grafu formuła „nowy wierzchołek bez jednokolorowej K5” (`extCNF`, budowana tutaj
  w Lean) jest niespełnialna; dowody LRAT (CaDiCaL, `r55ext/dowody.lrat`, generator `r55ext/gen.py`) sprawdza
  `Std.Tactic.BVDecide.LRAT.check` z udowodnioną poprawnością `check_sound`. Uruchomienie sprawdzacza na 656 dowodach
  idzie przez `native_decide`, więc twierdzenie zależy też od aksjomatu `Lean.ofReduceBool` (zaufanie do kompilatora
  Lean), co pokazuje `#print axioms`.
-/

open Std.Sat Std.Tactic.BVDecide

namespace RamseyCore.Ext656

/-! ### Katalog -/

def katStr : String := include_str "../r55ext/kat.txt"
def kat : Array String := ((katStr.splitOn "\n").filter (· ≠ "")).toArray
def dowStr : String := include_str "../r55ext/dowody.lrat"
def dow : Array String := (dowStr.splitOn "\n@\n").toArray

/-- bit numer k części danych napisu graph6 -/
def g6bit (s : ByteArray) (k : Nat) : Bool :=
  (((s.get! (1 + k / 6)).toNat - 63) >>> (5 - k % 6)) % 2 == 1

/-- kolor krawędzi {i,j} grafu z napisu graph6 (prawda = krawędź = czerwony) -/
def g6col (s : ByteArray) (i j : Nat) : Bool :=
  if i = j then false
  else if i < j then g6bit s (j * (j - 1) / 2 + i) else g6bit s (i * (i - 1) / 2 + j)

def cat (k : Nat) : Nat → Nat → Bool := g6col (kat.getD k "").toUTF8

theorem cat_symm (k : Nat) : Symm (cat k) := by
  intro x y
  unfold cat g6col
  by_cases h : x = y
  · subst h; rfl
  · have h' : ¬ y = x := fun e => h e.symm
    by_cases hxy : x < y
    · have : ¬ y < x := by omega
      simp [h, h', hxy, this]
    · have : y < x := by omega
      simp [h, h', hxy, this]

/-! ### Formuła rozszerzenia -/

def quads (n : Nat) : List (Nat × Nat × Nat × Nat) :=
  (List.range n).flatMap fun a => (List.range n).flatMap fun b =>
    (List.range n).flatMap fun c => (List.range n).filterMap fun d =>
      if a < b ∧ b < c ∧ c < d then some (a, b, c, d) else none

theorem mem_quads {n a b c d : Nat} (h : (a, b, c, d) ∈ quads n) : a < b ∧ b < c ∧ c < d ∧ d < n := by
  simp only [quads, List.mem_flatMap, List.mem_range, List.mem_filterMap] at h
  obtain ⟨a', _, b', _, c', _, d', hd, hq⟩ := h
  split at hq
  · rename_i hh; simp at hq; obtain ⟨rfl, rfl, rfl, rfl⟩ := hq; omega
  · simp at hq

def clause4 (a b c d : Nat) (pol : Bool) : CNF.Clause Nat :=
  CNF.Clause.ofLiterals [(a, pol), (b, pol), (c, pol), (d, pol)]

def red6 (col : Nat → Nat → Bool) (a b c d : Nat) : Bool :=
  col a b && col a c && col a d && col b c && col b d && col c d

def blue6 (col : Nat → Nat → Bool) (a b c d : Nat) : Bool :=
  !col a b && !col a c && !col a d && !col b c && !col b d && !col c d

def clauseOf (col : Nat → Nat → Bool) : Nat × Nat × Nat × Nat → Option (CNF.Clause Nat)
  | (a, b, c, d) =>
    if red6 col a b c d then some (clause4 a b c d false)
    else if blue6 col a b c d then some (clause4 a b c d true) else none

/-- zmienna i = kolor krawędzi (nowy wierzchołek, i); czerwona K4 zakazuje samych prawd, niebieska samych fałszów -/
def extCNF (col : Nat → Nat → Bool) : CNF Nat := ⟨((quads 42).filterMap (clauseOf col)).toArray⟩

theorem eval_clause4 (x : Nat → Bool) (a b c d : Nat) (pol : Bool) :
    (clause4 a b c d pol).eval x = (x a == pol || x b == pol || x c == pol || x d == pol) := by
  simp [clause4, CNF.Clause.eval, CNF.Clause.literals_ofLiterals, Bool.or_assoc]

/-- niespełnialność daje czwórkę, której nowy wierzchołek nie może dopełnić -/
theorem witness_of_unsat (col : Nat → Nat → Bool) (h : (extCNF col).Unsat) (x : Nat → Bool) :
    ∃ a b c d, a < b ∧ b < c ∧ c < d ∧ d < 42 ∧
      ((red6 col a b c d = true ∧ x a = true ∧ x b = true ∧ x c = true ∧ x d = true) ∨
       (blue6 col a b c d = true ∧ x a = false ∧ x b = false ∧ x c = false ∧ x d = false)) := by
  have hx := h x
  simp only [CNF.eval, extCNF, Array.all_eq_false] at hx
  obtain ⟨i, hi, hev⟩ := hx
  have hcl := Array.getElem_mem hi
  rw [List.mem_toArray] at hcl
  obtain ⟨⟨a, b, c, d⟩, hq, hc⟩ := List.mem_filterMap.mp hcl
  obtain ⟨h1, h2, h3, h4⟩ := mem_quads hq
  refine ⟨a, b, c, d, h1, h2, h3, h4, ?_⟩
  simp only [clauseOf] at hc
  split at hc
  · rename_i hr
    rw [← Option.some.inj hc, eval_clause4] at hev
    left; simp at hev; obtain ⟨⟨⟨p1, p2⟩, p3⟩, p4⟩ := hev; exact ⟨hr, p1, p2, p3, p4⟩
  · split at hc
    · rename_i _ hb
      rw [← Option.some.inj hc, eval_clause4] at hev
      right; simp at hev; obtain ⟨⟨⟨p1, p2⟩, p3⟩, p4⟩ := hev; exact ⟨hb, p1, p2, p3, p4⟩
    · simp at hc

/-! ### Część obliczeniowa: 656 dowodów LRAT -/

def proofOK (k : Nat) : Bool :=
  match LRAT.parseLRATProof (dow.getD k "" ++ "\n").toUTF8 with
  | .ok p => LRAT.check p (extCNF (cat k))
  | .error _ => false

theorem all_proofs : (List.range 656).all proofOK = true := by native_decide

theorem unsat_k {k : Nat} (hk : k < 656) : (extCNF (cat k)).Unsat := by
  have h := all_proofs
  simp only [List.all_eq_true, List.mem_range] at h
  have hk' := h k hk
  unfold proofOK at hk'
  split at hk'
  · exact LRAT.check_sound _ _ hk'
  · simp at hk'

/-- kontrola sensu: każdy z 656 grafów jest (5,5)-dobry na 42 wierzchołkach -/
theorem cat_good : (List.range 656).all (fun k => chk5p (cat k) 42 && chk5p (blue (cat k)) 42) = true := by
  native_decide

theorem kat_size : kat.size = 656 := by native_decide

/-! ### Most do kolorowań -/

/-- hipoteza pełności katalogu -/
def Complete656 : Prop :=
  ∀ red, Symm red → ∀ V : List Nat, V.Nodup → V.length = 42 → ¬ HasRed red V 5 → ¬ HasBlue red V 5 →
    ∃ k, k < 656 ∧ ∃ g : Nat → Nat, (∀ i, i < 42 → g i ∈ V) ∧
      (∀ i j, i < 42 → j < 42 → g i = g j → i = j) ∧
      (∀ i j, i < 42 → j < 42 → i ≠ j → red (g i) (g j) = cat k i j)

/-- **Pełność 656 grafów ⇒ R(5,5) ≤ 43** -/
theorem R55_of_complete (hc : Complete656) : Ramsey 5 5 43 := by
  intro red hs V hV hl
  apply Classical.byContradiction
  intro hno
  have hr : ¬ HasRed red V 5 := fun h => hno (Or.inl h)
  have hb : ¬ HasBlue red V 5 := fun h => hno (Or.inr h)
  match V, hV, hl, hr, hb with
  | w :: V', hV, hl, hr, hb =>
    have hw : w ∉ V' := (List.nodup_cons.mp hV).1
    have hV' : V'.Nodup := (List.nodup_cons.mp hV).2
    let W := V'.take 42
    have hWsub : ∀ x ∈ W, x ∈ V' := fun x hx => List.mem_of_mem_take hx
    have hWn : W.Nodup := List.Nodup.sublist (List.take_sublist _ _) hV'
    have hWl : W.length = 42 := by simp [W]; simp at hl; omega
    have hsub : ∀ x ∈ W, x ∈ w :: V' := fun x hx => List.mem_cons_of_mem _ (hWsub x hx)
    have hrW : ¬ HasRed red W 5 := fun ⟨S, hS, h1, h2⟩ => hr ⟨S, fun x hx => hsub x (hS x hx), h1, h2⟩
    have hbW : ¬ HasBlue red W 5 := fun ⟨S, hS, h1, h2⟩ => hb ⟨S, fun x hx => hsub x (hS x hx), h1, h2⟩
    obtain ⟨k, hk, g, hgV, hginj, hgc⟩ := hc red hs W hWn hWl hrW hbW
    obtain ⟨a, b, c, d, hab, hbc, hcd, hd, hcase⟩ :=
      witness_of_unsat (cat k) (unsat_k hk) (fun i => red w (g i))
    have ga := hgV a (by omega); have gb := hgV b (by omega)
    have gc := hgV c (by omega); have gd := hgV d (by omega)
    have nw : ∀ i, i < 42 → w ≠ g i := fun i hi e => hw (e ▸ hWsub _ (hgV i hi))
    have ne : ∀ i j, i < 42 → j < 42 → i ≠ j → g i ≠ g j := fun i j hi hj hij e => hij (hginj i j hi hj e)
    have hS5 : ([w, g a, g b, g c, g d]).Nodup := by
      simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false, List.nodup_nil, and_true]
      refine ⟨?_, ?_, ?_, ?_⟩
      · intro h; rcases h with h | h | h | h
        · exact nw a (by omega) h
        · exact nw b (by omega) h
        · exact nw c (by omega) h
        · exact nw d (by omega) h
      · intro h; rcases h with h | h | h
        · exact ne a b (by omega) (by omega) (by omega) h
        · exact ne a c (by omega) (by omega) (by omega) h
        · exact ne a d (by omega) (by omega) (by omega) h
      · intro h; rcases h with h | h
        · exact ne b c (by omega) (by omega) (by omega) h
        · exact ne b d (by omega) (by omega) (by omega) h
      · exact ⟨ne c d (by omega) (by omega) (by omega), id⟩
    have hmem : ∀ x ∈ [w, g a, g b, g c, g d], x ∈ w :: V' := by
      intro x hx
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hx
      rcases hx with rfl | rfl | rfl | rfl | rfl
      · simp
      all_goals exact hsub _ (by assumption)
    -- kolory par wewnątrz pięciu wierzchołków
    have e_ab := hgc a b (by omega) (by omega) (by omega)
    have e_ac := hgc a c (by omega) (by omega) (by omega)
    have e_ad := hgc a d (by omega) (by omega) (by omega)
    have e_bc := hgc b c (by omega) (by omega) (by omega)
    have e_bd := hgc b d (by omega) (by omega) (by omega)
    have e_cd := hgc c d (by omega) (by omega) (by omega)
    rcases hcase with ⟨h6, xa, xb, xc, xd⟩ | ⟨h6, xa, xb, xc, xd⟩
    · simp only [red6, Bool.and_eq_true] at h6
      obtain ⟨⟨⟨⟨⟨r1, r2⟩, r3⟩, r4⟩, r5⟩, r6⟩ := h6
      have f1 : red (g a) (g b) = true := e_ab.trans r1
      have f2 : red (g a) (g c) = true := e_ac.trans r2
      have f3 : red (g a) (g d) = true := e_ad.trans r3
      have f4 : red (g b) (g c) = true := e_bc.trans r4
      have f5 : red (g b) (g d) = true := e_bd.trans r5
      have f6 : red (g c) (g d) = true := e_cd.trans r6
      have wa : red w (g a) = true := xa
      have wb : red w (g b) = true := xb
      have wc : red w (g c) = true := xc
      have wd : red w (g d) = true := xd
      apply hr
      refine ⟨[w, g a, g b, g c, g d], hmem, rfl, hS5, ?_⟩
      intro x hx y hy hxy
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hx hy
      rcases hx with rfl | rfl | rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl | rfl | rfl <;>
        first
        | exact absurd rfl hxy
        | assumption
        | (rw [hs]; assumption)
    · simp only [blue6, Bool.and_eq_true, Bool.not_eq_true'] at h6
      obtain ⟨⟨⟨⟨⟨r1, r2⟩, r3⟩, r4⟩, r5⟩, r6⟩ := h6
      have f1 : red (g a) (g b) = false := e_ab.trans r1
      have f2 : red (g a) (g c) = false := e_ac.trans r2
      have f3 : red (g a) (g d) = false := e_ad.trans r3
      have f4 : red (g b) (g c) = false := e_bc.trans r4
      have f5 : red (g b) (g d) = false := e_bd.trans r5
      have f6 : red (g c) (g d) = false := e_cd.trans r6
      have wa : red w (g a) = false := xa
      have wb : red w (g b) = false := xb
      have wc : red w (g c) = false := xc
      have wd : red w (g d) = false := xd
      apply hb
      refine ⟨[w, g a, g b, g c, g d], hmem, rfl, hS5, ?_⟩
      intro x hx y hy hxy
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hx hy
      rcases hx with rfl | rfl | rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl | rfl | rfl <;>
        first
        | exact absurd rfl hxy
        | assumption
        | (rw [hs]; assumption)

end RamseyCore.Ext656
