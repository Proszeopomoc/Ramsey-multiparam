import RamseyCore.Ext656
import RamseyCore.Miekkie

/-!
  Pełność 656 ⇒ każde 2-kolorowanie K43 ma co najmniej DWIE różne jednobarwne K5 (Claude, 30.12.2026).
  Lean 4 core + Std (zweryfikowany sprawdzacz LRAT). Pomiar wcześniej: `research/claude/energia/` (gałąź
  claude/krzywa-przezycia): energia dołożonego wierzchołka ≥ 2 dla wszystkich 328 klas (5,5,42).

  Część obliczeniowa: dla każdego z 656 grafów formuła „nowy wierzchołek tworzy najwyżej jedną złą K5” (`cnf2`) jest
  niespełnialna. Kodowanie: klauzula każdej jednobarwnej czwórki q jest rozluźniona zmienną r_q (zmienna 42 + code q),
  a „najwyżej jedno r” kodują bity b_l (22 bity kodu czwórki): (¬r_q ∨ ±b_l). 328 dowodów LRAT (CaDiCaL,
  `r55en2/gen.py`); dla dopełnień (grafy 328..655) dowód grafu k − 328 z odwróconymi literałami zmiennych 1..42
  (`negProof`) — poprawność nie wymaga osobnego dowodu, bo każdy wynik sprawdza `LRAT.check` (`check_sound`).
  Sprawdzanie idzie przez `native_decide`, więc twierdzenie zależy też od `Lean.ofReduceBool`.

  Most (`witness2`): niespełnialność `cnf2` daje dla każdego pokolorowania nowych krawędzi DWIE różne naruszone czwórki.
  Twierdzenie `energia2`: przy `Complete656` każde (dowolne) 2-kolorowanie 43 wierzchołków ma dwie jednobarwne K5
  o różnych zbiorach wierzchołków. Argument: gdyby była najwyżej jedna (B), usuń wierzchołek w ∈ B; reszta jest dobra,
  więc izomorficzna z grafem katalogu; wtedy w tworzy najwyżej jedną złą K5 — sprzeczność z niespełnialnością.
-/

open Std.Sat Std.Tactic.BVDecide

namespace RamseyCore.Energia2

open RamseyCore.Ext656

/-! ### Formuła -/

def codeQ (a b c d : Nat) : Nat := ((a * 42 + b) * 42 + c) * 42 + d
def rvar (a b c d : Nat) : Nat := 42 + codeQ a b c d
def bvar (l : Nat) : Nat := 42 + 3111696 + l

def pol6 (col : Nat → Nat → Bool) (a b c d : Nat) : Option Bool :=
  if red6 col a b c d then some false else if blue6 col a b c d then some true else none

def relaxed (a b c d : Nat) (pol : Bool) : CNF.Clause Nat :=
  CNF.Clause.ofLiterals [(a, pol), (b, pol), (c, pol), (d, pol), (rvar a b c d, true)]

def amo (a b c d l : Nat) : CNF.Clause Nat :=
  CNF.Clause.ofLiterals [(rvar a b c d, false), (bvar l, (codeQ a b c d).testBit l)]

def clausesOf (col : Nat → Nat → Bool) : Nat × Nat × Nat × Nat → List (CNF.Clause Nat)
  | (a, b, c, d) => match pol6 col a b c d with
    | some p => relaxed a b c d p :: (List.range 22).map (amo a b c d)
    | none => []

def cnf2 (col : Nat → Nat → Bool) : CNF Nat := ⟨((quads 42).flatMap (clausesOf col)).toArray⟩

theorem eval_relaxed (y : Nat → Bool) (a b c d : Nat) (p : Bool) :
    (relaxed a b c d p).eval y = (y a == p || y b == p || y c == p || y d == p || y (rvar a b c d) == true) := by
  simp [relaxed, CNF.Clause.eval, CNF.Clause.literals_ofLiterals, Bool.or_assoc]

theorem eval_amo (y : Nat → Bool) (a b c d l : Nat) :
    (amo a b c d l).eval y = (y (rvar a b c d) == false || y (bvar l) == (codeQ a b c d).testBit l) := by
  simp [amo, CNF.Clause.eval, CNF.Clause.literals_ofLiterals]

/-! ### Dane i sprawdzenie -/

def dA : String := include_str "../r55en2/dowody_a.lrat"
def dB : String := include_str "../r55en2/dowody_b.lrat"
def dC : String := include_str "../r55en2/dowody_c.lrat"
def dD : String := include_str "../r55en2/dowody_d.lrat"
def dow2 : Array String :=
  (dA.splitOn "\n@\n").toArray ++ (dB.splitOn "\n@\n").toArray ++ (dC.splitOn "\n@\n").toArray ++
  (dD.splitOn "\n@\n").toArray

/-- odwrócenie znaku literałów zmiennych 1..42 (DIMACS) w części-klauzuli wiersza LRAT -/
def negLine (s : String) : String :=
  let w := (s.splitOn " ").filter (· ≠ "")
  match w with
  | [] => s
  | id :: rest =>
    if rest.head? == some "d" then s
    else
      let rec go (l : List String) (inCl : Bool) : List String :=
        match l with
        | [] => []
        | x :: xs =>
          if inCl then
            if x == "0" then x :: go xs false
            else
              let v := x.toInt!
              (if v.natAbs ≤ 42 then toString (-v) else x) :: go xs true
          else x :: go xs false
      " ".intercalate (id :: go rest true)

def negProof (p : String) : String := "\n".intercalate ((p.splitOn "\n").map negLine)

def ok2 (prf : String) (col : Nat → Nat → Bool) : Bool :=
  match LRAT.parseLRATProof (prf ++ "\n").toUTF8 with
  | .ok p => LRAT.check p (cnf2 col)
  | .error _ => false

def proofOK2 (k : Nat) : Bool :=
  if k < 328 then ok2 (dow2.getD k "") (cat k) else ok2 (negProof (dow2.getD (k - 328) "")) (cat k)

theorem dow2_size : dow2.size = 328 := by native_decide

theorem all_proofs2 : (List.range 656).all proofOK2 = true := by native_decide

theorem unsat2 {k : Nat} (hk : k < 656) : (cnf2 (cat k)).Unsat := by
  have h := all_proofs2
  simp only [List.all_eq_true, List.mem_range] at h
  have hk' := h k hk
  unfold proofOK2 ok2 at hk'
  split at hk'
  · split at hk'
    · exact LRAT.check_sound _ _ hk'
    · simp at hk'
  · split at hk'
    · exact LRAT.check_sound _ _ hk'
    · simp at hk'

/-! ### Most: dwie naruszone czwórki -/

/-- czwórka a<b<c<d<42 jednobarwna w col, którą nowy wierzchołek (kolory x) dopełnia do jednobarwnej K5 -/
abbrev viol (col : Nat → Nat → Bool) (x : Nat → Bool) (a b c d : Nat) : Prop :=
  a < b ∧ b < c ∧ c < d ∧ d < 42 ∧
    ((red6 col a b c d = true ∧ x a = true ∧ x b = true ∧ x c = true ∧ x d = true) ∨
     (blue6 col a b c d = true ∧ x a = false ∧ x b = false ∧ x c = false ∧ x d = false))

abbrev violQ (col : Nat → Nat → Bool) (x : Nat → Bool) (q : Nat × Nat × Nat × Nat) : Prop :=
  viol col x q.1 q.2.1 q.2.2.1 q.2.2.2

abbrev codeT (q : Nat × Nat × Nat × Nat) : Nat := codeQ q.1 q.2.1 q.2.2.1 q.2.2.2

theorem code_lt (a b c d : Nat) (ha : a < 42) (hb : b < 42) (hc : c < 42) (hd : d < 42) :
    codeQ a b c d < 3111696 := by
  unfold codeQ; omega

theorem bool_t {b : Bool} (h : ¬ b = false) : b = true := by cases b <;> simp_all
theorem bool_f {b : Bool} (h : ¬ b = true) : b = false := by cases b <;> simp_all

/-- niespełnialność daje dwie różne naruszone czwórki -/
theorem witness2 (col : Nat → Nat → Bool) (h : (cnf2 col).Unsat) (x : Nat → Bool) :
    ∃ q1 q2 : Nat × Nat × Nat × Nat, violQ col x q1 ∧ violQ col x q2 ∧ q1 ≠ q2 := by
  apply Classical.byContradiction
  intro hno
  have uniq : ∀ q1 q2, violQ col x q1 → violQ col x q2 → q1 = q2 := by
    intro q1 q2 h1 h2
    apply Classical.byContradiction
    intro hne
    exact hno ⟨q1, q2, h1, h2, hne⟩
  classical
  let y : Nat → Bool := fun v =>
    if v < 42 then x v
    else if v < 42 + 3111696 then decide (∃ q, violQ col x q ∧ codeT q = v - 42)
    else if hq : ∃ q, violQ col x q then (codeT (Classical.choose hq)).testBit (v - 42 - 3111696) else false
  have hy := h y
  simp only [CNF.eval, cnf2, Array.all_eq_false] at hy
  obtain ⟨i, hi, hev1⟩ := hy
  have hev := bool_f hev1
  have hcl := Array.getElem_mem hi
  rw [List.mem_toArray] at hcl
  obtain ⟨⟨a, b, c, d⟩, hq, hC⟩ := List.mem_flatMap.mp hcl
  obtain ⟨h1, h2, h3, h4⟩ := mem_quads hq
  have ya : y a = x a := by simp only [y]; exact if_pos (show a < 42 by omega)
  have yb : y b = x b := by simp only [y]; exact if_pos (show b < 42 by omega)
  have yc : y c = x c := by simp only [y]; exact if_pos (show c < 42 by omega)
  have yd : y d = x d := by simp only [y]; exact if_pos (show d < 42 by omega)
  have hcode := code_lt a b c d (by omega) (by omega) (by omega) h4
  have yr : y (rvar a b c d) = decide (∃ q, violQ col x q ∧ codeT q = codeQ a b c d) := by
    have c1 : ¬ (42 + codeQ a b c d < 42) := by omega
    have c2 : 42 + codeQ a b c d < 42 + 3111696 := by omega
    simp only [y, rvar]
    rw [if_neg c1, if_pos c2, Nat.add_sub_cancel_left]
  simp only [clausesOf] at hC
  split at hC
  · rename_i p hp
    simp only [List.mem_cons, List.mem_map, List.mem_range] at hC
    rcases hC with hC | ⟨l, hl, hC⟩
    · -- klauzula rozluźniona
      have hev' : (relaxed a b c d p).eval y = false := by rw [← hC]; exact hev
      rw [eval_relaxed, ya, yb, yc, yd, yr] at hev'
      simp only [Bool.or_eq_false_iff, beq_eq_false_iff_ne, ne_eq] at hev'
      obtain ⟨⟨⟨⟨xa, xb⟩, xc⟩, xd⟩, xr⟩ := hev'
      apply xr
      have hv : violQ col x (a, b, c, d) := by
        refine ⟨h1, h2, h3, h4, ?_⟩
        unfold pol6 at hp
        split at hp
        · rename_i hr6
          have : p = false := by injection hp with e; exact e.symm
          subst this
          left
          exact ⟨hr6, bool_t xa, bool_t xb, bool_t xc, bool_t xd⟩
        · split at hp
          · rename_i _ hb6
            have : p = true := by injection hp with e; exact e.symm
            subst this
            right
            exact ⟨hb6, bool_f xa, bool_f xb, bool_f xc, bool_f xd⟩
          · simp at hp
      simp only [decide_eq_true_eq]
      exact ⟨(a, b, c, d), hv, rfl⟩
    · -- klauzula „najwyżej jedno”
      have hev' : (amo a b c d l).eval y = false := by rw [← hC]; exact hev
      rw [eval_amo, yr] at hev'
      simp only [Bool.or_eq_false_iff, beq_eq_false_iff_ne, ne_eq] at hev'
      obtain ⟨hr1, hb1⟩ := hev'
      have hex : ∃ q, violQ col x q ∧ codeT q = codeQ a b c d := by
        apply Classical.byContradiction
        intro hn
        apply hr1
        simp only [decide_eq_false_iff_not]
        exact hn
      obtain ⟨q', hq', hcq'⟩ := hex
      have hex2 : ∃ q, violQ col x q := ⟨q', hq'⟩
      have hyb : y (bvar l) = (codeT (Classical.choose hex2)).testBit l := by
        have c1 : ¬ (42 + 3111696 + l < 42) := by omega
        have c2 : ¬ (42 + 3111696 + l < 42 + 3111696) := by omega
        have c3 : 42 + 3111696 + l - 42 - 3111696 = l := by omega
        simp only [y, bvar]
        rw [if_neg c1, if_neg c2, dif_pos hex2, c3]
      have e0 := uniq q' (Classical.choose hex2) hq' (Classical.choose_spec hex2)
      apply hb1
      rw [hyb, ← e0, hcq']
  · simp at hC

/-! ### Most do kolorowań -/

/-- jednobarwna K5 w V -/
abbrev MonoK5 (red : Nat → Nat → Bool) (V S : List Nat) : Prop :=
  (∀ x ∈ S, x ∈ V) ∧ S.length = 5 ∧ (RedClique red S ∨ BlueClique red S)

theorem piatka (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (w : Nat) (hw : w ∈ V) (k : Nat)
    (g : Nat → Nat) (hgV : ∀ i, i < 42 → g i ∈ V) (nw : ∀ i, i < 42 → w ≠ g i)
    (hginj : ∀ i j, i < 42 → j < 42 → g i = g j → i = j)
    (hgc : ∀ i j, i < 42 → j < 42 → i ≠ j → red (g i) (g j) = cat k i j)
    (a b c d : Nat) (hv : viol (cat k) (fun i => red w (g i)) a b c d) :
    MonoK5 red V [w, g a, g b, g c, g d] := by
  obtain ⟨hab, hbc, hcd, hd, hcase⟩ := hv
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
  have hmem : ∀ x ∈ [w, g a, g b, g c, g d], x ∈ V := by
    intro x hx
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hx
    rcases hx with rfl | rfl | rfl | rfl | rfl
    · exact hw
    · exact hgV a (by omega)
    · exact hgV b (by omega)
    · exact hgV c (by omega)
    · exact hgV d (by omega)
  have e_ab := hgc a b (by omega) (by omega) (by omega)
  have e_ac := hgc a c (by omega) (by omega) (by omega)
  have e_ad := hgc a d (by omega) (by omega) (by omega)
  have e_bc := hgc b c (by omega) (by omega) (by omega)
  have e_bd := hgc b d (by omega) (by omega) (by omega)
  have e_cd := hgc c d (by omega) (by omega) (by omega)
  refine ⟨hmem, rfl, ?_⟩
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
    left
    refine ⟨hS5, ?_⟩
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
    right
    refine ⟨hS5, ?_⟩
    intro x hx y hy hxy
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hx hy
    rcases hx with rfl | rfl | rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl | rfl | rfl <;>
      first
      | exact absurd rfl hxy
      | assumption
      | (rw [hs]; assumption)

theorem w_piatce (w x a b c d : Nat) (g : Nat → Nat) (h : x ∈ [w, g a, g b, g c, g d]) :
    x = w ∨ x = g a ∨ x = g b ∨ x = g c ∨ x = g d := by
  simp only [List.mem_cons, List.not_mem_nil, or_false] at h
  exact h

/-- **Pełność 656 ⇒ energia ≥ 2**: każde 2-kolorowanie 43 wierzchołków ma dwie jednobarwne K5
    o różnych zbiorach wierzchołków -/
theorem energia2 (hc : Complete656) (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hl : V.length = 43) :
    ∃ S1 S2, MonoK5 red V S1 ∧ MonoK5 red V S2 ∧ ∃ x, x ∈ S1 ∧ x ∉ S2 := by
  apply Classical.byContradiction
  intro H
  have H' : ∀ S1 S2, MonoK5 red V S1 → MonoK5 red V S2 → ∀ x, x ∈ S1 → x ∈ S2 := by
    intro S1 S2 h1 h2 x hx
    apply Classical.byContradiction
    intro hn
    exact H ⟨S1, S2, h1, h2, x, hx, hn⟩
  -- jakaś jednobarwna K5 istnieje
  have hB : ∃ B, MonoK5 red V B := by
    rcases R55_of_complete hc red hs V hV (by omega) with ⟨B, hBV, hBl, hBc⟩ | ⟨B, hBV, hBl, hBc⟩
    · exact ⟨B, hBV, hBl, Or.inl hBc⟩
    · exact ⟨B, hBV, hBl, Or.inr hBc⟩
  obtain ⟨B, hBm⟩ := hB
  have hBl := hBm.2.1
  match B, hBm, hBl with
  | w :: B', hBm, _ =>
    have hwB : w ∈ w :: B' := List.mem_cons_self ..
    have hwV : w ∈ V := hBm.1 w hwB
    let W := V.erase w
    have hWsub : ∀ x ∈ W, x ∈ V := fun x hx => (mem_erase_nd hV hx).2
    have hWn : W.Nodup := List.Nodup.sublist (List.erase_sublist ..) hV
    have hWl : W.length = 42 := by have := len_erase_mem hwV; simp only [W]; omega
    have hwW : w ∉ W := fun h => (mem_erase_nd hV h).1 rfl
    -- reszta bez w jest dobra
    have hrW : ¬ HasRed red W 5 := by
      intro ⟨S, hS, h1, h2⟩
      have := H' (w :: B') S hBm ⟨fun x hx => hWsub x (hS x hx), h1, Or.inl h2⟩ w hwB
      exact hwW (hS w this)
    have hbW : ¬ HasBlue red W 5 := by
      intro ⟨S, hS, h1, h2⟩
      have := H' (w :: B') S hBm ⟨fun x hx => hWsub x (hS x hx), h1, Or.inr h2⟩ w hwB
      exact hwW (hS w this)
    obtain ⟨k, hk, g, hgV, hginj, hgc⟩ := hc red hs W hWn hWl hrW hbW
    obtain ⟨q1, q2, hv1, hv2, hne⟩ := witness2 (cat k) (unsat2 hk) (fun i => red w (g i))
    have hgV' : ∀ i, i < 42 → g i ∈ V := fun i hi => hWsub _ (hgV i hi)
    have nw : ∀ i, i < 42 → w ≠ g i := fun i hi e => hwW (e ▸ hgV i hi)
    obtain ⟨a1, b1, c1, d1⟩ := q1
    obtain ⟨a2, b2, c2, d2⟩ := q2
    dsimp only [violQ, viol] at hv1 hv2
    have m1 := piatka red hs V w hwV k g hgV' nw hginj hgc a1 b1 c1 d1 hv1
    have m2 := piatka red hs V w hwV k g hgV' nw hginj hgc a2 b2 c2 d2 hv2
    obtain ⟨o1, o2, o3, o4, _⟩ := hv1
    obtain ⟨p1, p2, p3, p4, _⟩ := hv2
    have inc := H' _ _ m1 m2
    have pos : ∀ i, i < 42 → g i ∈ [w, g a2, g b2, g c2, g d2] → i = a2 ∨ i = b2 ∨ i = c2 ∨ i = d2 := by
      intro i hi hm
      rcases w_piatce w (g i) a2 b2 c2 d2 g hm with e | e | e | e | e
      · exact absurd e.symm (nw i hi)
      · exact Or.inl (hginj i a2 hi (by omega) e)
      · exact Or.inr (Or.inl (hginj i b2 hi (by omega) e))
      · exact Or.inr (Or.inr (Or.inl (hginj i c2 hi (by omega) e)))
      · exact Or.inr (Or.inr (Or.inr (hginj i d2 hi (by omega) e)))
    have ea := pos a1 (by omega) (inc _ (by simp))
    have eb := pos b1 (by omega) (inc _ (by simp))
    have ec := pos c1 (by omega) (inc _ (by simp))
    have ed := pos d1 (by omega) (inc _ (by simp))
    apply hne
    have : a1 = a2 ∧ b1 = b2 ∧ c1 = c2 ∧ d1 = d2 := by omega
    obtain ⟨r1, r2, r3, r4⟩ := this
    rw [r1, r2, r3, r4]

end RamseyCore.Energia2
