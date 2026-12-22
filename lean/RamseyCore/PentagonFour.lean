import RamseyCore.PentagonPacking

/-!
  Cztery rozłączne pięciokąty (Claude, 22.12.2026).

  Jedyna przesłanka: `PentFreeBound 4 5 16`, czyli każde dwukolorowanie 16 wierzchołków
  bez czerwonej K4 i bez niebieskiej K5 zawiera indukowany pięciokąt. Poza Lean sprawdzono ją
  SAT-em (CaDiCaL i Glucose) oraz dowodem DRAT zweryfikowanym przez drat-trim:
  research/claude/pieciokat-prog/. Tu jest jawną hipotezą, tak jak `Ramsey 4 5 25` w Pentagon43.

  Wynik: P(5,5) ≤ 12 + 16 = 28 (istniejący `pent_step` i `pentFree44_twelve`), więc z 43 wierzchołków
  wycina się pięciokąty z kolejnych zbiorów 43, 38, 33, 28, a R(5,5) ≤ 43 ⇔ BlocksFourPent.
-/

namespace RamseyCore.CoreCover43

/-- Dopełnienie pięciokąta jest pięciokątem: cykl v,a,d,e,b przechodzi w cykl v,d,b,a,e. -/
theorem pent_compl {c c' : Colour} (hc : Symm c) (hneg : ∀ x y, c' x y = !c x y)
    {V : List Nat} {v : Nat} (h : Pentagon c V v) : Pentagon c' V v := by
  obtain ⟨a,b,d,e,ha,hb,hd,he,nd,va,ad,de,be,vb,vd,ve,ab,ae,bd⟩ := h
  refine ⟨d,e,b,a,hd,he,hb,ha,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩
  · simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil] at nd ⊢; grind
  all_goals simp only [hneg, Bool.not_eq_eq_eq_not, Bool.not_true, Bool.not_false]
  all_goals first | assumption | (rw [hc]; assumption)

theorem hasPent_compl {c c' : Colour} (hc : Symm c) (hneg : ∀ x y, c' x y = !c x y)
    {V : List Nat} (h : HasPent c V) : HasPent c' V := by
  obtain ⟨v,hv,p⟩ := h
  exact ⟨v,hv,pent_compl hc hneg p⟩

/-- Zamiana kolorów: P(s,t) = P(t,s). -/
theorem pentFree_symm {s t n : Nat} (h : PentFreeBound s t n) : PentFreeBound t s n := by
  intro c hc V hv sz free
  let c' : Colour := fun x y => !c x y
  have hs' : Symm c' := by intro x y; simp [c', hc x y]
  have back : ∀ x y, c x y = !c' x y := by intro x y; simp [c']
  have free' : ¬ HasPent c' V := fun hp => free (hasPent_compl hs' back hp)
  rcases h c' hs' V hv sz free' with ⟨S,hsub,hlen,hS⟩ | ⟨S,hsub,hlen,hS⟩
  · right; exact ⟨S,hsub,hlen,hS.1,fun x hx y hy hxy => by simpa [c'] using hS.2 x hx y hy hxy⟩
  · left; exact ⟨S,hsub,hlen,hS.1,fun x hx y hy hxy => by simpa [c'] using hS.2 x hx y hy hxy⟩

/-- Przesłanka obliczeniowa (poza Lean: SAT + DRAT, zob. nagłówek). -/
def PentFree45_16 : Prop := PentFreeBound 4 5 16

/-- P(5,5) ≤ 28 z przesłanki P(4,5) ≤ 16. -/
theorem pentFree55_28 (h45 : PentFree45_16) : PentFreeBound 5 5 28 := by
  have h := pent_step (s := 4) (t := 4) (by decide) (by decide) pentFree44_twelve h45 (pentFree_symm h45)
  rwa [show 12 + max 16 16 = 28 from by decide] at h

/-- `pack_bound` dla dowolnego udowodnionego progu m zamiast 32. -/
theorem pack_bound_of {m : Nat} (bound : PentFreeBound 5 5 m) (k : Nat) (c : Colour) (hc : Symm c)
    (V : List Nat) (hv : V.Nodup) (sz : m+5*k ≤ V.length) (hn : ¬ Mono5 c V) : Packs c V (k+1) := by
  have hp : HasPent c V := by
    apply Classical.byContradiction
    intro h
    exact hn (bound c hc V hv (by omega) h)
  obtain ⟨v,hv',a,b,d,e,ha,hb,hd,he,nd,rest⟩ := hp
  let A := [v,a,d,e,b]
  have subA : ∀ x ∈ A, x ∈ V := by intro x hx; simp [A] at hx; grind
  have cycleA : HasPent c A :=
    ⟨v,by simp [A],a,b,d,e,by simp [A],by simp [A],by simp [A],by simp [A],nd,rest⟩
  let B := (((((V.erase v).erase a).erase d).erase e).erase b)
  have cut (W : List Nat) (x : Nat) := List.le_length_erase (l := W) (a := x)
  have eraseND (W : List Nat) (h : W.Nodup) (x : Nat) := List.Nodup.sublist (List.erase_sublist (a := x)) h
  have n1 := eraseND V hv v
  have n2 := eraseND _ n1 a
  have n3 := eraseND _ n2 d
  have n4 := eraseND _ n3 e
  have n5 := eraseND _ n4 b
  have subB : ∀ x ∈ B, x ∈ V ∧ x ∉ A := by
    intro x h
    simp only [B,n4.mem_erase_iff,n3.mem_erase_iff,n2.mem_erase_iff,n1.mem_erase_iff,hv.mem_erase_iff] at h
    simp [A]; grind
  refine ⟨A,B,rfl,nd,cycleA,subA,subB,?_⟩
  cases k with
  | zero => trivial
  | succ k =>
    have h1 := cut V v
    have h2 := cut (V.erase v) a
    have h3 := cut ((V.erase v).erase a) d
    have h4 := cut (((V.erase v).erase a).erase d) e
    have h5 := cut ((((V.erase v).erase a).erase d).erase e) b
    apply pack_bound_of bound k c hc B n5 (by dsimp [B]; omega)
    intro hm
    have sub : ∀ i ∈ B, i∈V := fun i h => (subB i h).1
    exact hn (hm.elim (fun h => .inl (red_mono sub h)) (fun h => .inr (blue_mono sub h)))

/-- Każdy kontrprzykład na 43 wierzchołkach ma 4 rozłączne pięciokąty (przy przesłance). -/
theorem four_pentagons (h45 : PentFree45_16) (c : Colour) (hc : Symm c) (V : List Nat)
    (hv : V.Nodup) (sz : V.length = 43) (hn : ¬ Mono5 c V) : Packs c V 4 :=
  pack_bound_of (pentFree55_28 h45) 3 c hc V hv (by omega) hn

def BlocksFourPent : Prop :=
  ∀ c : Colour, Symm c → ∀ V : List Nat, V.Nodup → V.length=43 → Packs c V 4 → Mono5 c V

theorem upper_iff_blocks_four (h45 : PentFree45_16) : Ramsey 5 5 43 ↔ BlocksFourPent := by
  constructor
  · intro h c hc V hv sz _
    exact h c hc V hv (by omega)
  · intro h
    apply upper_iff_blocks_two.mpr
    intro c hc V hv sz _
    apply Classical.byContradiction
    intro hn
    exact hn (h c hc V hv sz (four_pentagons h45 c hc V hv sz hn))

#print axioms pentFree_symm
#print axioms pentFree55_28
#print axioms four_pentagons
#print axioms upper_iff_blocks_four

end RamseyCore.CoreCover43
