/-
  R(5,5) > 42, kernel-checked: Exoo's 2-colouring of K42 has no red K5 and no blue K5.
  Row i of the adjacency matrix is stored as a bitmask (bit j = 1 iff ij is red).
  Source: the author's file exoo42_adjacency_matrix.txt.
-/
import RamseyCore.Witnesses
namespace RamseyCore

def exooMask : Array Nat := #[
  2280274621574,
  162502732045,
  325005464091,
  650010928166,
  1300021856324,
  2600043712648,
  802040914192,
  1604081828641,
  3208163657410,
  2018280803716,
  4034414123785,
  3675076703762,
  2952106888229,
  1506167261259,
  3012334522519,
  1626622533934,
  3253245198941,
  2108443952314,
  4216887904629,
  4035729298154,
  3673412085205,
  2948777659307,
  1499500418903,
  2998996643503,
  1599980330334,
  3199977437885,
  2001908364666,
  4003816729333,
  3609586947562,
  2820053642197,
  1243671386027,
  2488416512855,
  570196582062,
  1153278066013,
  2315146066618,
  232245622132,
  464491244265,
  928982488530,
  1308209163172,
  2341540419400,
  285034327696,
  570068655393]

def exoo42 (i j : Nat) : Bool := i != j && (exooMask.getD i 0).testBit j

theorem exoo42_symm : ((List.range 42).all fun i => (List.range 42).all fun j => exoo42 i j == exoo42 j i) = true := by
  decide +kernel

theorem R55_red_noK5 : noClique5 exoo42 42 := chk5p_sound _ _ (by decide +kernel)
theorem R55_blue_noK5 : noClique5 (blue exoo42) 42 := chk5p_sound _ _ (by decide +kernel)

/-- R(5,5) > 42 -/
theorem R55_gt_42 : noClique5 exoo42 42 ∧ noClique5 (blue exoo42) 42 := ⟨R55_red_noK5, R55_blue_noK5⟩

end RamseyCore
