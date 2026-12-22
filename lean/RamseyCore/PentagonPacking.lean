import RamseyCore.PentagonIncidence

namespace RamseyCore.CoreCover43

private theorem degrees_sum (c : Colour) (V : List Nat) (hv : V.Nodup) (v : Nat) (h : v ∈ V) :
    (side c true V v).length + (side c false V v).length + 1 = V.length := by
  simpa [side] using (red_blue_split c V v ▸ len_others V hv v h : _)

private theorem local47 (c : Colour) (hc : Symm c) (V : List Nat) (hv : V.Nodup) (sz : V.length=12)
    (free : ¬ HasPent c V) (nr : ¬ HasRed c V 4) (nb : ¬ HasBlue c V 4) (v : Nat) (mem : v ∈ V) :
    let a := (side c true V v).length
    let b := (side c false V v).length
    (a=4 ∧ b=7) ∨ (a=7 ∧ b=4) := by
  have w := pent_windows (by decide) pent33 pent34 pent43 c hc V hv free nr nb v mem
  have z := degrees_sum c V hv v mem
  simp [reds,blues,side] at w z ⊢
  omega

private theorem seven_red (c : Colour) (hc : Symm c) (A : List Nat) (ha : A.Nodup) (sz : A.length=7)
    (free : ¬ HasPent c A) (nr : ¬ HasRed c A 3) (nb : ¬ HasBlue c A 4) :
    total A (fun u => (side c true A u).length) = 14 := by
  calc
    _ = total A (fun _ => 2) := by
      apply eq_total
      intro u hu
      have w := pent_windows (by decide) (pentLeft 2) (pentLeft 3) pent33 c hc A ha free nr nb u hu
      have z := degrees_sum c A ha u hu
      simp [reds,blues,side] at w z ⊢
      omega
    _ = _ := by rw [const_total,sz]

private theorem seven_blue (c : Colour) (hc : Symm c) (A : List Nat) (ha : A.Nodup) (sz : A.length=7)
    (free : ¬ HasPent c A) (nr : ¬ HasRed c A 4) (nb : ¬ HasBlue c A 3) :
    total A (fun u => (side c false A u).length) = 14 := by
  calc
    _ = total A (fun _ => 2) := by
      apply eq_total
      intro u hu
      have w := pent_windows (by decide) (pentRight 2) pent33 (pentRight 3) c hc A ha free nr nb u hu
      have z := degrees_sum c A ha u hu
      simp [reds,blues,side] at w z ⊢
      omega
    _ = _ := by rw [const_total,sz]

private theorem strict_total (V : List Nat) (f : Nat → Nat) (n : Nat)
    (le : ∀ i ∈ V, f i ≤ n) (lt : ∃ i ∈ V, f i < n) :
    total V f < V.length*n := by
  induction V with
  | nil => simp at lt
  | cons a V ih =>
    obtain ⟨i,hi,hlt⟩ := lt
    have hh := le a (by simp)
    have tail : ∀ i ∈ V, f i ≤ n := fun i h => le i (by simp [h])
    change f a + total V f < (V.length+1)*n
    rw [Nat.add_mul, Nat.one_mul]
    rcases List.mem_cons.mp hi with rfl | hin
    · have h := le_total V f (fun _ => n) tail
      rw [const_total] at h; omega
    · have := ih tail ⟨i,hin,hlt⟩; omega

private theorem small_four (c : Colour) (k : Bool) (A : List Nat) (ha : A.Nodup) (sz : A.length=4)
    (notFull : ¬ (∀ x ∈ A, ∀ y ∈ A, x≠y → c x y=k)) :
    total A (fun u => (side c k A u).length) < 12 := by
  have each (x : Nat) (hx : x∈A) := degrees_sum c A ha x hx
  have weak (x : Nat) (hx : x∈A) : (side c k A x).length ≤ 3 := by
    have := each x hx; cases k <;> omega
  have more : ∃ x ∈ A, (side c k A x).length < 3 := by
    apply Classical.byContradiction
    intro no
    apply notFull
    intro x hx y hy ne
    have deg3 : (side c k A x).length = 3 := by
      have := weak x hx
      have h : ¬ (side c k A x).length < 3 := fun z => no ⟨x,hx,z⟩
      omega
    have sp := each x hx
    by_cases h : c x y = k
    · exact h
    · have mem : y ∈ side c (!k) A x := by
        cases k <;> cases e : c x y <;> simp_all [side,Ne.symm ne]
      have positive := List.length_pos_of_mem mem
      cases k <;> simp only [Bool.not_true,Bool.not_false] at positive <;> omega
  simpa [sz] using strict_total A (fun u => (side c k A u).length) 3 weak more

theorem pentFree44_twelve : PentFreeBound 4 4 12 := by
  intro c hc V hv size free
  let W := V.take 12
  have nd : W.Nodup := List.Nodup.sublist (List.take_sublist ..) hv
  have n : W.length=12 := by simp [W,Nat.min_eq_left size]
  have sub : ∀ x ∈ W, x ∈ V := fun _ h => List.mem_of_mem_take h
  have fw : ¬ HasPent c W := fun h => free (pent_mono sub h)
  apply Classical.byContradiction
  intro no
  have nr : ¬ HasRed c W 4 := fun h => no (.inl (red_mono sub h))
  have nb : ¬ HasBlue c W 4 := fun h => no (.inr (blue_mono sub h))
  have lim (v : Nat) (mem : v∈W) : localLoad c true W v + localLoad c false W v ≤ 64 := by
    let A := side c true W v
    let B := side c false W v
    have am (i : Nat) (hi : i∈A) : i∈W ∧ i≠v ∧ c v i=true := by simpa [A,side] using hi
    have bm (i : Nat) (hi : i∈B) : i∈W ∧ i≠v ∧ c v i=false := by simpa [B,side] using hi
    have sa : ∀ i ∈ A, i∈W := fun i h => (am i h).1
    have sb : ∀ i ∈ B, i∈W := fun i h => (bm i h).1
    have na : A.Nodup := nodup_filter _ W nd
    have nb' : B.Nodup := nodup_filter _ W nd
    have nx : ¬ HasRed c A 3 := by
      rintro ⟨S,hs,sz,cl⟩
      exact nr (add_red hc mem (fun h => (am v (hs v h)).2.1 rfl)
        (fun i hi => sa i (hs i hi)) cl sz (fun i hi => (am i (hs i hi)).2.2))
    have ny : ¬ HasBlue c B 3 := by
      rintro ⟨S,hs,sz,cl⟩
      exact nb (add_blue hc mem (fun h => (bm v (hs v h)).2.1 rfl)
        (fun i hi => sb i (hs i hi)) cl sz (fun i hi => (bm i (hs i hi)).2.2))
    have load := load_identity c hc W nd v mem
    change _ = A.length+B.length+A.length*B.length+
      total A (fun u => (side c true A u).length)+total B (fun u => (side c false B u).length) at load
    rcases local47 c hc W nd n fw nr nb v mem with ⟨a,b⟩|⟨a,b⟩
    · change A.length=4 at a; change B.length=7 at b
      have h1 := small_four c true A na a (fun z => nr ⟨A,sa,a,na,z⟩)
      have h2 := seven_blue c hc B nb' b (fun h => fw (pent_mono sb h)) (fun h => nr (red_mono sb h)) ny
      rw [a,b,h2] at load; omega
    · change A.length=7 at a; change B.length=4 at b
      have h1 := seven_red c hc A na a (fun h => fw (pent_mono sa h)) nx (fun h => nb (blue_mono sa h))
      have h2 := small_four c false B nb' b (fun z => nb ⟨B,sb,b,nb',z⟩)
      rw [a,b,h1] at load; omega
  have hh := le_total W _ (fun _ => 64) lim
  rw [add_total,load_sum c hc true,load_sum c hc false,←add_total,const_total,n] at hh
  have eqs : total W (fun u => (side c true W u).length*(side c true W u).length +
               (side c false W u).length*(side c false W u).length) = W.length*65 := by
    rw [←const_total]
    apply eq_total
    intro u hu
    rcases local47 c hc W nd n fw nr nb u hu with ⟨a,b⟩|⟨a,b⟩ <;> rw [a,b]
  rw [eqs,n] at hh
  omega

theorem pentFree55_32 : PentFreeBound 5 5 32 := by
  have a : PentFreeBound 4 5 20 := pent_step (by decide) (by decide) pent34 pent35 pentFree44_twelve
  have b : PentFreeBound 5 4 20 := pent_step (by decide) (by decide) pent43 pentFree44_twelve pent53
  exact pent_step (by decide) (by decide) pentFree44_twelve a b

/-- Each layer names five vertices and a disjoint region containing the remaining cycles. -/
def Packs (c : Colour) (V : List Nat) : Nat → Prop
  | 0 => True
  | k+1 => ∃ A B : List Nat, A.length=5 ∧ A.Nodup ∧ HasPent c A ∧
      (∀ x ∈ A, x ∈ V) ∧ (∀ x ∈ B, x ∈ V ∧ x ∉ A) ∧ Packs c B k

theorem pack_bound (k : Nat) (c : Colour) (hc : Symm c) (V : List Nat)
    (hv : V.Nodup) (sz : 32+5*k ≤ V.length) (hn : ¬ Mono5 c V) : Packs c V (k+1) := by
  have hp : HasPent c V := by
    apply Classical.byContradiction
    intro h
    exact hn (pentFree55_32 c hc V hv (by omega) h)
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
    apply pack_bound k c hc B n5 (by dsimp [B]; omega)
    intro hm
    have sub : ∀ i ∈ B, i∈V := fun i h => (subB i h).1
    exact hn (hm.elim (fun h => .inl (red_mono sub h)) (fun h => .inr (blue_mono sub h)))

def BlocksThreePent : Prop :=
  ∀ c : Colour, Symm c → ∀ V : List Nat, V.Nodup → V.length=43 → Packs c V 3 → Mono5 c V

theorem upper_iff_blocks_three : Ramsey 5 5 43 ↔ BlocksThreePent := by
  constructor
  · intro h c hc V hv sz _
    exact h c hc V hv (by omega)
  · intro h
    apply upper_iff_blocks_two.mpr
    intro c hc V hv sz _
    apply Classical.byContradiction
    intro hn
    exact hn (h c hc V hv sz (pack_bound 2 c hc V hv (by omega) hn))

#print axioms upper_iff_blocks_three
end RamseyCore.CoreCover43
