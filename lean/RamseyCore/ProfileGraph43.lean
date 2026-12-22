import RamseyCore.ProfileSix

namespace RamseyCore.ProfileCertificate
open CoreCover43

private theorem mono_of_five43 (c : Colour) (hc : Symm c) (a b d e f : Nat)
    (hab : a<b) (hbd : b<d) (hde : d<e) (hef : e<f) (h43 : f<43)
    (k : Bool) (edges : [c a b,c a d,c a e,c a f,c b d,c b e,c b f,c d e,c d f,c e f].all (· == k) = true) :
    Mono5 c (List.range 43) := by
  let S := [a,b,d,e,f]
  have sub : ∀ x ∈ S, x ∈ List.range 43 := by
    intro x hx
    simp [S] at hx
    apply List.mem_range.mpr
    omega
  have nd : S.Nodup := by simp [S] <;> omega
  have pairs : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → c x y = k := by
    intro x hx y hy ne
    simp [S] at hx hy
    simp at edges
    rcases hx with rfl|rfl|rfl|rfl|rfl <;> rcases hy with rfl|rfl|rfl|rfl|rfl <;>
      first | contradiction | solve_by_elim (maxDepth := 3) [And.left, And.right] |
        (rw [hc]; grind) | grind
  cases k
  · exact Or.inr ⟨S,sub,rfl,nd,pairs⟩
  · exact Or.inl ⟨S,sub,rfl,nd,pairs⟩

/-- All two-colourings extending this labelled core contain a monochromatic
    five if its profile certificate excludes five more vertices. -/
theorem labelled_six_block (g : Old) (block : ¬ SixFit g)
    (c : Colour) (hc : Symm c)
    (induced : ∀ i j : I37, i<j → c i.val j.val = g i j) :
    Mono5 c (List.range 43) := by
  apply Classical.byContradiction
  intro hn
  apply block
  let x (i : Fin 6) (u : I37) := c u.val (37+i.val)
  refine ⟨x, ?_, ?_⟩
  · intro i q k hq hit
    obtain ⟨a,b,d,e⟩ := q
    simp [four] at hq
    unfold hits4 at hit
    dsimp [x] at hit
    have hab : a < b := by grind
    have hbd : b < d := by grind
    have hde : d < e := by grind
    apply hn
    apply mono_of_five43 c hc a.val b.val d.val e.val (37+i.val)
      hab hbd hde (by omega) (by omega) k
    simp
    grind [Fin.lt_def]
  · intro i j hij
    let k := c (37+i.val) (37+j.val)
    refine ⟨k, ?_⟩
    intro t ht hi hj
    obtain ⟨a,b,d⟩ := t
    simp [three] at ht
    simp [hits3, x] at hi hj
    have hab : a < b := by grind
    have hbd : b < d := by grind
    apply hn
    apply mono_of_five43 c hc a.val b.val d.val (37+i.val) (37+j.val)
      hab hbd (by omega) (by omega) (by omega) k
    simp [k] at *
    grind [Fin.lt_def]

end RamseyCore.ProfileCertificate
