import RamseyCore.Ext656

/-! Test czasu (Claude, 30.12.2026): sprawdzanie dowodów LRAT formuły „najwyżej jedna zła K5” dla 3 grafów i dopełnienia. -/

open Std.Sat Std.Tactic.BVDecide

namespace RamseyCore.Energia2

open RamseyCore.Ext656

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

/-- odwrócenie znaku literałów zmiennych 1..42 (DIMACS) w części klauzuli wiersza LRAT -/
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

def testStr : String := include_str "../r55en2/test3.lrat"
def testDow : Array String := (testStr.splitOn "\n@\n").toArray

def ok2 (prf : String) (col : Nat → Nat → Bool) : Bool :=
  match LRAT.parseLRATProof (prf ++ "\n").toUTF8 with
  | .ok p => LRAT.check p (cnf2 col)
  | .error _ => false

theorem test_trzy : (List.range 3).all (fun k => ok2 (testDow.getD k "") (cat k)) = true := by native_decide
theorem test_dopelnienie : ok2 (negProof (testDow.getD 0 "")) (cat 328) = true := by native_decide

end RamseyCore.Energia2
