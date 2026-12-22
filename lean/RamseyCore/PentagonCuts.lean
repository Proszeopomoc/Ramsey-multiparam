import RamseyCore.Pentagon43

namespace RamseyCore.CoreCover43

private theorem joinBlue (c : Colour) (hc : Symm c) (Q S : List Nat)
    (hq : BlueClique c Q) (hs : BlueClique c S)
    (disj : ∀ x ∈ Q, ∀ y ∈ S, x ≠ y)
    (cross : ∀ x ∈ Q, ∀ y ∈ S, c x y = false) : BlueClique c (Q ++ S) := by
  let f : Colour := fun i j => !c i j
  have a : RedClique f Q := ⟨hq.1,fun i hi j hj ne => by simp [f,hq.2 i hi j hj ne]⟩
  have b : RedClique f S := ⟨hs.1,fun i hi j hj ne => by simp [f,hs.2 i hi j hj ne]⟩
  have h := joinRed f (fun i j => congrArg Bool.not (hc i j)) Q S a b disj
    (fun i hi j hj => by simp [f,cross i hi j hj])
  exact ⟨h.1,fun i hi j hj ne => by simpa [f] using h.2 i hi j hj ne⟩

/-- Two anchor cliques bound a whole common neighbourhood, including any
    unused anchor vertices which have the same prescribed incidences. -/
theorem two_clique_bound (c : Colour) (hc : Symm c) (V R B C : List Nat) (hn : ¬ Mono5 c V)
    (rc : RedClique c R) (bc : BlueClique c B) (nc : C.Nodup)
    (sr : ∀ i ∈ R, i ∈ V) (sb : ∀ i ∈ B, i ∈ V) (sc : ∀ i ∈ C, i ∈ V)
    (red : ∀ i ∈ R, ∀ j ∈ C, i ≠ j ∧ c i j = true)
    (blue : ∀ i ∈ B, ∀ j ∈ C, i ≠ j ∧ c i j = false)
    (s t m : Nat) (rs : R.length+s=5) (bt : B.length+t=5) (small : Ramsey s t m) :
    C.length < m := by
  apply Nat.lt_of_not_le
  intro large
  rcases small c hc C nc large with ⟨S,sub,n,cl⟩ | ⟨S,sub,n,cl⟩
  · apply hn
    left
    refine ⟨R++S,?_,by simpa [n] using rs,
      joinRed c hc R S rc cl (fun i hi j hj => (red i hi j (sub j hj)).1)
        (fun i hi j hj => (red i hi j (sub j hj)).2)⟩
    intro x hx
    rcases List.mem_append.mp hx with hr|hs
    · exact sr x hr
    · exact sc x (sub x hs)
  · apply hn
    right
    refine ⟨B++S,?_,by simpa [n] using bt,
      joinBlue c hc B S bc cl (fun i hi j hj => (blue i hi j (sub j hj)).1)
        (fun i hi j hj => (blue i hi j (sub j hj)).2)⟩
    intro x hx
    rcases List.mem_append.mp hx with hb|hs
    · exact sb x hb
    · exact sc x (sub x hs)

end RamseyCore.CoreCover43
