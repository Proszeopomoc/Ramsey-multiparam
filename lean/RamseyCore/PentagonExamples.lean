import RamseyCore.PentagonCuts

namespace RamseyCore.CoreCover43.PentagonCounts

def labels := List.range 5
def profiles := List.range 32

def edge (i j : Nat) : Bool := let d := max i j - min i j; d == 1 || d == 4

def cliqueSize (mask : Nat) (k : Bool) : Nat :=
  if mask == 0 then 0 else
    if labels.any (fun i => labels.any (fun j =>
        i < j && mask.testBit i && mask.testBit j && edge i j == k)) then 2 else 1

def upper (s t : Nat) : Nat :=
  match min s t, max s t with
  | 3, 3 => 6
  | 3, 4 => 9
  | 3, 5 => 14
  | 4, 4 => 18
  | 4, 5 => 25
  | _, _ => 0

def fits (p r b : Nat) : Bool := (p &&& r) == r && (p &&& b) == 0
def valid (r b : Nat) : Bool := (r &&& b) == 0 && (r ||| b) != 0

def cut (ns : Array Nat) (r b : Nat) : Bool :=
  if !valid r b then true else
    let interior := labels.countP fun v => !(r ||| b).testBit v &&
      labels.all (fun i => (!r.testBit i || edge v i) && (!b.testBit i || !edge v i))
    let outer := (profiles.filter (fun p => fits p r b)).foldl (fun n p => n + ns[p]!) 0
    interior + outer < upper (5-cliqueSize r true) (5-cliqueSize b false)

def checkCounts (ns : Array Nat) (degree : Nat) : Bool :=
  ns.size == 32 && ns.toList.sum == 38 &&
    2 + (profiles.filter (fun p => p.testBit 0)).foldl (fun n p => n+ns[p]!) 0 == degree &&
    profiles.all (fun r => profiles.all (cut ns r))

theorem cut_count : (profiles.map (fun r => profiles.countP (valid r))).sum = 242 := by decide +kernel

def counts22 : Array Nat := #[0, 3, 0, 5, 0, 0, 3, 0, 3, 0, 0, 0, 1, 4, 0, 0, 0, 0, 3, 3, 0, 5, 0, 0, 0, 0, 5, 0, 0, 0, 3, 0]
theorem passes22 : checkCounts counts22 22 = true := by decide +kernel

def counts23 : Array Nat := #[0, 3, 0, 5, 0, 0, 3, 0, 3, 0, 0, 0, 0, 5, 0, 0, 0, 0, 3, 3, 0, 5, 0, 0, 0, 0, 5, 0, 0, 0, 3, 0]
theorem passes23 : checkCounts counts23 23 = true := by decide +kernel

def counts24 : Array Nat := #[0, 3, 0, 5, 0, 0, 5, 0, 3, 0, 0, 0, 0, 5, 0, 0, 0, 0, 1, 3, 0, 5, 0, 0, 0, 0, 5, 0, 0, 0, 2, 1]
theorem passes24 : checkCounts counts24 24 = true := by decide +kernel

end RamseyCore.CoreCover43.PentagonCounts
