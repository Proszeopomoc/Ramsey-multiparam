/-!
# Graf rodzi ciag: w_k = tr(A^k)

Liczymy w jadrze Lean (bez heurystyk) ciagi zamknietych spacerow dla dwoch
grafow krytycznych i sprawdzamy ich rekurencje liniowe na pierwszych wyrazach.
To jest sprawdzenie skonczonej liczby wyrazow (k < 16), a nie dowod dla
wszystkich k; dla wszystkich k wynika to z Cayleya–Hamiltona (nie formalizowane tu).
-/
namespace RamseyCore.WalkSeq

def adj (n : Nat) (S : List Nat) (i j : Nat) : Nat :=
  if i != j && (S.contains ((j + n - i) % n) || S.contains ((i + n - j) % n)) then 1 else 0

def mul (n : Nat) (A B : Nat → Nat → Nat) : Array (Array Nat) :=
  (Array.range n).map fun i => (Array.range n).map fun j =>
    (List.range n).foldl (fun s t => s + A i t * B t j) 0

def get (M : Array (Array Nat)) (i j : Nat) : Nat := (M.getD i #[]).getD j 0

def powers (n : Nat) (S : List Nat) : Nat → Array (Array Nat)
  | 0 => (Array.range n).map fun i => (Array.range n).map fun j => if i = j then 1 else 0
  | k+1 => let P := powers n S k; mul n (get P) (adj n S)

def tr (n : Nat) (M : Array (Array Nat)) : Nat := (List.range n).foldl (fun s i => s + get M i i) 0

/-- w_k dla k = 0..K-1 -/
def walks (n : Nat) (S : List Nat) (K : Nat) : List Nat :=
  (List.range K).map fun k => tr n (powers n S k)

-- C5 (R(3,3) > 5)
theorem c5_walks : walks 5 [1] 9 = [5, 0, 10, 0, 30, 10, 100, 70, 350] := by decide +kernel
/-- rekurencja z wielomianu minimalnego (x-2)(x^2+x-1) = x^3 - x^2 - 3x + 2 -/
theorem c5_rec : (List.range 13).all (fun k =>
    let w := walks 5 [1] 16
    w.getD (k+3) 0 + 2 * w.getD k 0 == w.getD (k+2) 0 + 3 * w.getD (k+1) 0) = true := by
  decide +kernel

-- Paley 17 (R(4,4) > 17), reszty kwadratowe mod 17
theorem p17_walks : walks 17 [1,2,4,8,9,13,15,16] 6 = [17, 0, 136, 408, 4488, 31960] := by
  decide +kernel
/-- (x-8)(x^2+x-4) = x^3 - 7x^2 - 12x + 32 -/
theorem p17_rec : (List.range 9).all (fun k =>
    let w := walks 17 [1,2,4,8,9,13,15,16] 12
    w.getD (k+3) 0 + 32 * w.getD k 0 == 7 * w.getD (k+2) 0 + 12 * w.getD (k+1) 0) = true := by
  decide +kernel

-- warunek Ramseya widoczny jako zero ciagu: C13(1,5) (R(3,5) > 13) nie ma trojkatow, wiec w_3 = 0
theorem c13_w3_zero : (walks 13 [1,5] 4).getD 3 1 = 0 := by decide +kernel

end RamseyCore.WalkSeq
