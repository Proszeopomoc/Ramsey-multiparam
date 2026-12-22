import RamseyCore.Cross43

namespace RamseyCore.CoreCover43

private theorem red4_escape (c : Colour) (hc : Symm c) (V S : List Nat)
    (hn : ¬ Mono5 c V) (sz : S.length = 4) (cl : RedClique c S)
    (sub : ∀ x ∈ S, x ∈ V) (v : Nat) (hv : v ∈ V) (out : v ∉ S) :
    ∃ x ∈ S, c v x = false := by
  apply Classical.byContradiction
  intro h
  apply hn
  left
  refine ⟨v::S,?_,by simp [sz],extend_red c hc v S cl out ?_⟩
  · intro x hx
    rcases List.mem_cons.mp hx with rfl | hs
    · exact hv
    · exact sub x hs
  · intro x hx
    cases e : c v x
    · exact False.elim (h ⟨x,hx,e⟩)
    · rfl

private theorem blue4_escape (c : Colour) (hc : Symm c) (V S : List Nat)
    (hn : ¬ Mono5 c V) (sz : S.length = 4) (cl : BlueClique c S)
    (sub : ∀ x ∈ S, x ∈ V) (v : Nat) (hv : v ∈ V) (out : v ∉ S) :
    ∃ x ∈ S, c v x = true := by
  apply Classical.byContradiction
  intro h
  apply hn
  right
  refine ⟨v::S,?_,by simp [sz],extend_blue c hc v S cl out ?_⟩
  · intro x hx
    rcases List.mem_cons.mp hx with rfl | hs
    · exact hv
    · exact sub x hs
  · intro x hx
    cases e : c v x
    · rfl
    · exact False.elim (h ⟨x,hx,e⟩)

/-- The two groups are internally monochromatic in opposite colours.
    Every row of the cross matrix has a blue entry and every column a red entry. -/
def Anchor (c : Colour) (V : List Nat) (v : Nat) : Prop :=
  ∃ A B : List Nat, A.length = 4 ∧ B.length = 4 ∧ BlueClique c A ∧ RedClique c B ∧
    (∀ a ∈ A, a ∈ V ∧ a ≠ v ∧ c v a = true) ∧
    (∀ b ∈ B, b ∈ V ∧ b ≠ v ∧ c v b = false) ∧
    (∀ a ∈ A, ∃ b ∈ B, c a b = false) ∧ (∀ b ∈ B, ∃ a ∈ A, c a b = true)

theorem anchor_at_every_vertex (h45 : Ramsey 4 5 25) (c : Colour) (hc : Symm c)
    (V : List Nat) (hv : V.Nodup) (sz : V.length = 43) (hn : ¬ Mono5 c V)
    (v : Nat) (mem : v ∈ V) : Anchor c V v := by
  let R := V.filter (fun x => x != v && c v x)
  let B := V.filter (fun x => x != v && !c v x)
  have rmem (x : Nat) (h : x ∈ R) : x ∈ V ∧ x ≠ v ∧ c v x = true := by simpa [R] using h
  have bmem (x : Nat) (h : x ∈ B) : x ∈ V ∧ x ≠ v ∧ c v x = false := by simpa [B] using h
  have hr := R55_red_degree_window h45 c hc V hv (fun h => hn (.inl h)) (fun h => hn (.inr h)) v mem
  have hb := blue_degree_window 4 4 25 (ramsey_symm 4 5 25 h45) c hc V hv
    (fun h => hn (.inl h)) (fun h => hn (.inr h)) v mem
  have split := red_blue_split c V v
  have other := len_others V hv v mem
  have rr : 18 ≤ R.length := by dsimp [R]; omega
  have bb : 18 ≤ B.length := by dsimp [B]; omega
  have small : Ramsey 4 4 18 := small_bounds 1 (Or.inl rfl)
  have ac : HasBlue c R 4 := by
    rcases small c hc R (nodup_filter _ V hv) rr with ⟨S,sub,n,cl⟩ | blue
    · obtain ⟨x,hx,e⟩ := red4_escape c hc V S hn n cl (fun y hy => (rmem y (sub y hy)).1)
        v mem (fun h => (rmem v (sub v h)).2.1 rfl)
      have := (rmem x (sub x hx)).2.2
      grind
    · exact blue
  have bc : HasRed c B 4 := by
    rcases small c hc B (nodup_filter _ V hv) bb with red | ⟨S,sub,n,cl⟩
    · exact red
    · obtain ⟨x,hx,e⟩ := blue4_escape c hc V S hn n cl (fun y hy => (bmem y (sub y hy)).1)
        v mem (fun h => (bmem v (sub v h)).2.1 rfl)
      have := (bmem x (sub x hx)).2.2
      grind
  obtain ⟨X,sx,nx,clx⟩ := ac
  obtain ⟨Y,sy,ny,cly⟩ := bc
  have disj (a : Nat) (ha : a ∈ X) (h : a ∈ Y) : False := by
    have := (rmem a (sx a ha)).2.2
    have := (bmem a (sy a h)).2.2
    grind
  refine ⟨X,Y,nx,ny,clx,cly,fun a ha => rmem a (sx a ha),fun b hb' => bmem b (sy b hb'),?_,?_⟩
  · intro a ha
    exact red4_escape c hc V Y hn ny cly (fun y hy => (bmem y (sy y hy)).1)
      a (rmem a (sx a ha)).1 (disj a ha)
  · intro b hy
    obtain ⟨a,ha,e⟩ := blue4_escape c hc V X hn nx clx (fun y hh => (rmem y (sx y hh)).1)
      b (bmem b (sy b hy)).1 (fun hh => disj b hh hy)
    exact ⟨a,ha,(hc a b).trans e⟩

end RamseyCore.CoreCover43
