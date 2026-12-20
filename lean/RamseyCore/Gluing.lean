import RamseyCore.Witnesses
import RamseyCore.WalkSeq
/-!
# Sklejanie grafow = dzialanie na ciagach

Iloczyn leksykograficzny G[H] (kazdy wierzcholek G zastapiony kopia H) mnozy
klike i zbior niezalezny. C5[C5]: 25 wierzcholkow, bez K5 w obu kolorach.
Ciag spacerow sklejenia wyliczamy wylacznie z ciagu C5 (wzor) i porownujemy
z liczeniem na grafie (skonczenie wiele wyrazow).
-/
namespace RamseyCore.Gluing
open RamseyCore RamseyCore.WalkSeq

def c5 (i j : Nat) : Bool := circ 5 [1] i j
/-- C5[C5] na wierzcholkach 5*a+b -/
def lex55 (i j : Nat) : Bool := if i / 5 = j / 5 then c5 (i % 5) (j % 5) else c5 (i / 5) (j / 5)

theorem R55_gt_25_gluing : noClique5 lex55 25 ∧ noClique5 (blue lex55) 25 :=
  ⟨chk5p_sound _ _ (by decide +kernel), chk5p_sound _ _ (by decide +kernel)⟩

def lexN (i j : Nat) : Nat := if lex55 i j then 1 else 0
def lexWalks (K : Nat) : List Nat := (List.range K).map fun k =>
  let P := (List.range k).foldl (fun (P : Array (Array Nat)) _ => mul 25 (get P) lexN)
    ((Array.range 25).map fun i => (Array.range 25).map fun j => if i = j then 1 else 0)
  tr 25 P

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | n+1, k+1 => binom n k + binom n (k+1)

/-- wzor: w_k(G[H]) + n*e^k = sum_j C(k,j) m^j e^(k-j) a_j + n*b_k ; tu G=H=C5, n=m=5, e=2 -/
def formula (a : List Nat) (k : Nat) : Nat :=
  (List.range (k+1)).foldl (fun s j => s + binom k j * 5^j * 2^(k-j) * a.getD j 0) 0 + 5 * a.getD k 0

theorem lex_walks_formula : (List.range 7).all (fun k =>
    (lexWalks 7).getD k 0 + 5 * 2^k == formula (walks 5 [1] 7) k) = true := by decide +kernel

end RamseyCore.Gluing
