import RamseyCore.Pentagon43

namespace RamseyCore.CoreCover43

def HasPent (c : Colour) (V : List Nat) := ∃ v ∈ V, Pentagon c V v

theorem pent_mono {c : Colour} {U V : List Nat} (sub : ∀ i ∈ U, i ∈ V)
    (h : HasPent c U) : HasPent c V := by
  obtain ⟨v,hv,a,b,d,e,ha,hb,hd,he,rest⟩ := h
  exact ⟨v,sub _ hv,a,b,d,e,sub _ ha,sub _ hb,sub _ hd,sub _ he,rest⟩

def PentFreeBound (s t n : Nat) : Prop :=
  ∀ c : Colour, Symm c → ∀ V : List Nat, V.Nodup → n ≤ V.length → ¬ HasPent c V →
    HasRed c V s ∨ HasBlue c V t

private theorem from_ramsey {s t n} (h : Ramsey s t n) : PentFreeBound s t n :=
  fun c hc V hv sz _ => h c hc V hv sz

theorem red_mono {c : Colour} {U V : List Nat} {s : Nat} (sub : ∀ i ∈ U, i ∈ V)
    (h : HasRed c U s) : HasRed c V s := by
  obtain ⟨S,hs,n,cl⟩ := h
  exact ⟨S,fun i hi => sub i (hs i hi),n,cl⟩

theorem blue_mono {c : Colour} {U V : List Nat} {s : Nat} (sub : ∀ i ∈ U, i ∈ V)
    (h : HasBlue c U s) : HasBlue c V s := by
  obtain ⟨S,hs,n,cl⟩ := h
  exact ⟨S,fun i hi => sub i (hs i hi),n,cl⟩

theorem add_red {c : Colour} (hc : Symm c) {S V : List Nat} {v s : Nat}
    (mem : v ∈ V) (out : v ∉ S) (sub : ∀ i ∈ S, i ∈ V) (cl : RedClique c S)
    (len : S.length = s) (cross : ∀ x ∈ S, c v x = true) : HasRed c V (s+1) := by
  refine ⟨v::S,?_,by simp [len],extend_red c hc v S cl out cross⟩
  intro i hi
  rcases List.mem_cons.mp hi with rfl | hs
  · exact mem
  · exact sub i hs

theorem add_blue {c : Colour} (hc : Symm c) {S V : List Nat} {v t : Nat}
    (mem : v ∈ V) (out : v ∉ S) (sub : ∀ i ∈ S, i ∈ V) (cl : BlueClique c S)
    (len : S.length = t) (cross : ∀ x ∈ S, c v x = false) : HasBlue c V (t+1) := by
  refine ⟨v::S,?_,by simp [len],extend_blue c hc v S cl out cross⟩
  intro i hi
  rcases List.mem_cons.mp hi with rfl | hs
  · exact mem
  · exact sub i hs

def reds (c : Colour) (V : List Nat) (v : Nat) := V.filter (fun x => x != v && c v x)
def blues (c : Colour) (V : List Nat) (v : Nat) := V.filter (fun x => x != v && !c v x)

theorem pent_windows {s t d r b : Nat} (td : 0<t)
    (D : PentFreeBound s t d) (R : PentFreeBound s (t+1) r) (B : PentFreeBound (s+1) t b)
    (c : Colour) (hc : Symm c) (V : List Nat) (hv : V.Nodup) (free : ¬ HasPent c V)
    (nr : ¬ HasRed c V (s+1)) (nb : ¬ HasBlue c V (t+1)) (v : Nat) (mem : v ∈ V) :
    (reds c V v).length < r ∧ (blues c V v).length < b ∧
    ((reds c V v).length < d ∨ (blues c V v).length < d) := by
  let X := V.filter (fun x => x != v && c v x)
  let Y := V.filter (fun x => x != v && !c v x)
  have xmem (i : Nat) (hi : i ∈ X) : i ∈ V ∧ i ≠ v ∧ c v i = true := by simpa [X] using hi
  have ymem (i : Nat) (hi : i ∈ Y) : i ∈ V ∧ i ≠ v ∧ c v i = false := by simpa [Y] using hi
  have sx : ∀ i ∈ X, i ∈ V := fun i h => (xmem i h).1
  have sy : ∀ i ∈ Y, i ∈ V := fun i h => (ymem i h).1
  have fx : ¬ HasPent c X := fun h => free (pent_mono sx h)
  have fy : ¬ HasPent c Y := fun h => free (pent_mono sy h)
  have nx : ¬ HasRed c X s := by
    rintro ⟨S,hs,n,cl⟩
    exact nr (add_red hc mem (fun h => (xmem v (hs v h)).2.1 rfl)
      (fun i hi => sx i (hs i hi)) cl n (fun i hi => (xmem i (hs i hi)).2.2))
  have ny : ¬ HasBlue c Y t := by
    rintro ⟨S,hs,n,cl⟩
    exact nb (add_blue hc mem (fun h => (ymem v (hs v h)).2.1 rfl)
      (fun i hi => sy i (hs i hi)) cl n (fun i hi => (ymem i (hs i hi)).2.2))
  have xr : X.length < r := by
    apply Nat.lt_of_not_le; intro h
    exact (R c hc X (nodup_filter _ V hv) h fx).elim nx (fun z => nb (blue_mono sx z))
  have yb : Y.length < b := by
    apply Nat.lt_of_not_le; intro h
    exact (B c hc Y (nodup_filter _ V hv) h fy).elim (fun z => nr (red_mono sy z)) ny
  refine ⟨xr,yb,?_⟩
  apply Classical.byContradiction
  intro small
  have xd : d ≤ X.length := by change ¬ (X.length < d ∨ Y.length < d) at small; omega
  have yd : d ≤ Y.length := by change ¬ (X.length < d ∨ Y.length < d) at small; omega
  obtain ⟨A,sa,la,ca⟩ := (D c hc X (nodup_filter _ V hv) xd fx).resolve_left nx
  obtain ⟨T,st,lt,ct⟩ := (D c hc Y (nodup_filter _ V hv) yd fy).resolve_right ny
  have separated (i : Nat) (ha : i ∈ A) (ht : i ∈ T) : False := by
    have := (xmem i (sa i ha)).2.2
    have := (ymem i (st i ht)).2.2
    grind
  have rows (a : Nat) (ha : a ∈ A) : ∃ j ∈ T, c a j = false := by
    apply Classical.byContradiction; intro h
    apply nr (add_red hc (sx a (sa a ha)) (separated a ha) (fun j hj => sy j (st j hj)) ct lt ?_)
    intro j hj
    cases e : c a j <;> first | rfl | exact False.elim (h ⟨j,hj,e⟩)
  have cols (j : Nat) (hj : j ∈ T) : ∃ a ∈ A, c a j = true := by
    apply Classical.byContradiction; intro h
    apply nb (add_blue hc (sy j (st j hj)) (fun h => separated j h hj) (fun a ha => sx a (sa a ha)) ca la ?_)
    intro a ha
    rw [hc]
    cases e : c a j <;> first | rfl | exact False.elim (h ⟨a,ha,e⟩)
  have ne : A ≠ [] := by intro h; simp [h] at la; omega
  obtain ⟨a,ha,b',hb,u,hu,e,he,au,bu,ae,be⟩ := checkerboard c A T ne rows cols
  obtain ⟨ma,va,ra⟩ := xmem a (sa a ha)
  obtain ⟨mb,vb,rb⟩ := xmem b' (sa b' hb)
  obtain ⟨mu,vu,ru⟩ := ymem u (st u hu)
  obtain ⟨me,ve,re⟩ := ymem e (st e he)
  apply free
  refine ⟨v,mem,a,b',u,e,ma,mb,mu,me,?_,ra,au,ct.2 u hu e he (by grind),be,rb,ru,re,
    ca.2 a ha b' hb (by grind),ae,bu⟩
  simp; grind

theorem pent_step {s t d r b : Nat} (td : 0<t) (pos : 0<d)
    (D : PentFreeBound s t d) (R : PentFreeBound s (t+1) r) (B : PentFreeBound (s+1) t b) :
    PentFreeBound (s+1) (t+1) (d + max r b) := by
  intro c hc V hv size free
  apply Classical.byContradiction
  intro no
  have nr : ¬ HasRed c V (s+1) := fun h => no (.inl h)
  have nb : ¬ HasBlue c V (t+1) := fun h => no (.inr h)
  obtain ⟨v,mem⟩ : ∃ v, v ∈ V := by cases V with
                                      | nil => simp at size; omega
                                      | cons v V => exact ⟨v,by simp⟩
  have w := pent_windows td D R B c hc V hv free nr nb v mem
  have split := red_blue_split c V v
  have oth := len_others V hv v mem
  unfold reds blues at w
  omega

theorem pentLeft (n : Nat) : PentFreeBound 2 (n+1) (n+1) := from_ramsey (ramsey_two n)

theorem pentRight (n : Nat) : PentFreeBound (n+1) 2 (n+1) :=
  from_ramsey (ramsey_symm _ _ _ (ramsey_two n))

theorem pent33 : PentFreeBound 3 3 5 := pent_step (by decide) (by decide) (pentLeft 1) (pentLeft 2) (pentRight 2)

theorem pent34 : PentFreeBound 3 4 8 := pent_step (by decide) (by decide) (pentLeft 2) (pentLeft 3) pent33

theorem pent43 : PentFreeBound 4 3 8 := pent_step (by decide) (by decide) (pentRight 2) pent33 (pentRight 3)

theorem pent35 : PentFreeBound 3 5 12 := pent_step (by decide) (by decide) (pentLeft 3) (pentLeft 4) pent34

theorem pent53 : PentFreeBound 5 3 12 := pent_step (by decide) (by decide) (pentRight 3) pent43 (pentRight 4)

theorem pent44 : PentFreeBound 4 4 13 := pent_step (by decide) (by decide) pent33 pent34 pent43

theorem pent45 : PentFreeBound 4 5 21 := pent_step (by decide) (by decide) pent34 pent35 pent44

theorem pent54 : PentFreeBound 5 4 21 := pent_step (by decide) (by decide) pent43 pent44 pent53

theorem pentFree55 : PentFreeBound 5 5 34 := pent_step (by decide) (by decide) pent44 pent45 pent54

theorem pent_after_deletions_of {n : Nat} (bound : PentFreeBound 5 5 n) (c : Colour) (hc : Symm c) (V L : List Nat)
    (hv : V.Nodup) (size : n+L.length ≤ V.length) (hn : ¬ Mono5 c V) :
    ∃ U : List Nat, (∀ x ∈ U, x ∈ V ∧ x ∉ L) ∧ HasPent c U := by
  induction L generalizing V with
  | nil =>
    refine ⟨V,fun x hx => ⟨hx,by simp⟩,?_⟩
    apply Classical.byContradiction
    intro no
    exact hn (bound c hc V hv (by simpa using size) no)
  | cons a L ih =>
    have sub : ∀ i ∈ V.erase a, i ∈ V := fun _ h => List.erase_subset h
    have low := List.le_length_erase (a := a) (l := V)
    have hlen : n+L.length ≤ (V.erase a).length := by simp at size; omega
    have no : ¬ Mono5 c (V.erase a) := by
      intro h
      exact hn (h.elim (fun z => .inl (red_mono sub z)) (fun z => .inr (blue_mono sub z)))
    obtain ⟨U,hu,hp⟩ := ih (V.erase a) (List.Nodup.sublist List.erase_sublist hv) hlen no
    refine ⟨U,?_,hp⟩
    intro i hi
    obtain ⟨old,avoid⟩ := hu i hi
    obtain ⟨ne,mem⟩ := hv.mem_erase_iff.mp old
    exact ⟨mem,by simp [ne,avoid]⟩

abbrev pent_after_deletions := @pent_after_deletions_of 34 pentFree55

def TwoPent (c : Colour) (V : List Nat) : Prop :=
  ∃ A B : List Nat, (∀ x ∈ A, x ∈ V) ∧ (∀ x ∈ B, x ∈ V) ∧
    (∀ x ∈ B, x ∉ A) ∧ HasPent c A ∧ HasPent c B

theorem two_pentagons (c : Colour) (hc : Symm c) (V : List Nat)
    (hv : V.Nodup) (size : 39 ≤ V.length) (hn : ¬ Mono5 c V) : TwoPent c V := by
  have hp : HasPent c V := by
    apply Classical.byContradiction
    intro h
    exact hn (pentFree55 c hc V hv (by omega) h)
  obtain ⟨v,hv',a,b,d,e,ha,hb,hd,he,rest⟩ := hp
  let A := [v,a,b,d,e]
  obtain ⟨B,sub,pb⟩ := pent_after_deletions c hc V A hv (by simpa [A] using size) hn
  refine ⟨A,B,?_,fun x hx => (sub x hx).1,fun x hx => (sub x hx).2,?_,pb⟩
  · intro x hx
    simp [A] at hx
    grind
  · exact ⟨v,by simp [A],a,b,d,e,by simp [A],by simp [A],by simp [A],by simp [A],rest⟩

def BlocksTwoPent : Prop :=
  ∀ c : Colour, Symm c → ∀ V : List Nat, V.Nodup → V.length = 43 → TwoPent c V → Mono5 c V

theorem upper_iff_blocks_two : Ramsey 5 5 43 ↔ BlocksTwoPent := by
  constructor
  · intro h c hc V hv sz _
    exact h c hc V hv (by omega)
  · intro h c hc V hv size
    let W := V.take 43
    have hw : W.Nodup := List.Nodup.sublist (List.take_sublist ..) hv
    have sz : W.length = 43 := by simp [W,Nat.min_eq_left size]
    have sub : ∀ x ∈ W, x ∈ V := fun _ hx => List.mem_of_mem_take hx
    have hm : Mono5 c W := by
      apply Classical.byContradiction
      intro hn
      exact hn (h c hc W hw sz (two_pentagons c hc W hw (by omega) hn))
    exact hm.elim (fun z => .inl (red_mono sub z)) (fun z => .inr (blue_mono sub z))

end RamseyCore.CoreCover43
