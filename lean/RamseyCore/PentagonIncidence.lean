import RamseyCore.PentagonCover

namespace RamseyCore.CoreCover43

def total {α : Type} (V : List α) (f : α → Nat) := (V.map f).sum

theorem eq_total {α : Type} (V : List α) (f g : α → Nat)
    (h : ∀ x ∈ V, f x = g x) : total V f = total V g := by
  induction V with
  | nil => rfl
  | cons a V ih =>
    change f a + total V f = g a + total V g
    rw [h a (by simp),ih (fun x hx => h x (by simp [hx]))]

theorem le_total {α : Type} (V : List α) (f g : α → Nat)
    (h : ∀ x ∈ V, f x ≤ g x) : total V f ≤ total V g := by
  induction V with
  | nil => exact Nat.le_refl _
  | cons a V ih => exact Nat.add_le_add (h a (by simp)) (ih (fun x hx => h x (by simp [hx])))

theorem add_total {α : Type} (V : List α) (f g : α → Nat) :
    total V (fun x => f x + g x) = total V f + total V g := by
  induction V with
  | nil => rfl
  | cons a V ih => change f a + g a + total V (fun x => f x + g x) = f a + total V f + (g a + total V g); rw [ih]; omega

theorem const_total {α : Type} (V : List α) (n : Nat) :
    total V (fun _ => n) = V.length * n := by
  induction V with
  | nil => simp [total]
  | cons a V ih =>
    change n + total V (fun _ => n) = (V.length+1)*n
    rw [ih,Nat.add_mul]; omega

private theorem swap_total (V W : List Nat) (f : Nat → Nat → Nat) :
    total V (fun v => total W (f v)) = total W (fun w => total V (fun v => f v w)) := by
  induction V with
  | nil => simpa [total] using (const_total W 0).symm
  | cons a V ih =>
    change total W (f a) + total V _ = total W (fun w => f a w + total V (fun v => f v w))
    rw [add_total,ih]

private theorem filter_total (V : List Nat) (p : Nat → Bool) (f : Nat → Nat) :
    total (V.filter p) f = total V (fun x => if p x then f x else 0) := by
  induction V with
  | nil => rfl
  | cons a V ih => cases h : p a <;> simp [h,total] at * <;> assumption

def side (c : Colour) (k : Bool) (V : List Nat) (v : Nat) :=
  V.filter (fun x => x != v && c v x == k)

private theorem side_sym (c : Colour) (hc : Symm c) (k : Bool) (u v : Nat) :
    (v != u && c u v == k) = (u != v && c v u == k) := by
  rw [hc u v]; by_cases h : u=v
  · subst u; rfl
  · rw [bne_iff_ne.mpr h, bne_iff_ne.mpr (Ne.symm h)]

def localLoad (c : Colour) (k : Bool) (V : List Nat) (v : Nat) :=
  total (side c k V v) (fun u => (side c k V u).length)

theorem load_sum (c : Colour) (hc : Symm c) (k : Bool) (V : List Nat) :
    total V (localLoad c k V) = total V (fun u => (side c k V u).length * (side c k V u).length) := by
  unfold localLoad side
  simp only [filter_total]
  rw [swap_total]
  apply eq_total
  intro u _
  simp only [side_sym c hc k _ u]
  rw [← filter_total, const_total]

private theorem same_degree (V : List Nat) (p : Nat → Bool) :
    (V.filter p).length = total V (fun x => if p x then 1 else 0) := by
  simpa [const_total] using filter_total V p (fun _ => 1)

private theorem partition_degree (c : Colour) (V : List Nat) (hv : V.Nodup) (v : Nat) (mem : v ∈ V)
    (p : Nat → Bool) : (V.filter p).length =
      (if p v then 1 else 0) + ((side c true V v).filter p).length + ((side c false V v).filter p).length := by
  have one : total V (fun x => if x = v then (if p x then 1 else 0) else 0) = (if p v then 1 else 0) := by
    induction V with
    | nil => simp at mem
    | cons a V ih =>
      have nd := List.nodup_cons.mp hv
      by_cases eq : a=v
      · subst a
        have z : total V (fun x => if x = v then (if p x then 1 else 0) else 0) = 0 := by
          calc
            _ = total V (fun _ => 0) := eq_total _ _ _ (by intro x hx; have ne : x≠v := fun h => nd.1 (h ▸ hx); simp [ne])
            _ = 0 := by rw [const_total]; omega
        change (if v=v then _ else 0) + total V (fun x => if x = v then (if p x then 1 else 0) else 0) = _
        simp [z]
      · have m : v ∈ V := by simpa [eq,Ne.symm eq] using mem
        change (if a=v then _ else 0) + total V (fun x => if x = v then (if p x then 1 else 0) else 0) = _
        simp [eq, ih nd.2 m]
  rw [same_degree, same_degree ((side c true V v)), same_degree ((side c false V v))]
  unfold side
  rw [filter_total,filter_total,←one,←add_total,←add_total]
  apply eq_total
  intro x _
  by_cases e : x=v <;> cases a : c v x <;> cases b : p x <;> simp [e,a,b]
  
private theorem side_load (c : Colour) (hc : Symm c) (V : List Nat) (hv : V.Nodup)
    (v : Nat) (mem : v ∈ V) (k : Bool) :
    localLoad c k V v = (side c k V v).length +
      total (side c k V v) (fun u => (side c k (side c true V v) u).length) +
      total (side c k V v) (fun u => (side c k (side c false V v) u).length) := by
  rw [←Nat.mul_one (side c k V v).length,←const_total,←add_total,←add_total]
  apply eq_total
  intro u hu
  have e := (List.mem_filter.mp hu).2
  have f : (v != u && c u v == k) = true := by simpa only [side_sym c hc k v u] using e
  simpa [side,f] using partition_degree c V hv v mem (fun x => x != u && c u x == k)

private theorem cross_sum (c : Colour) (hc : Symm c) (A B : List Nat)
    (disj : ∀ a ∈ A, ∀ b ∈ B, a ≠ b) :
    total A (fun a => (side c true B a).length) +
    total B (fun b => (side c false A b).length) = A.length*B.length := by
  unfold side
  simp only [same_degree]
  rw [swap_total B A,←add_total]
  calc
    _ = total A (fun _ => B.length) := by
      apply eq_total
      intro a ha
      rw [←add_total]
      calc
        _ = total B (fun _ => 1) := by
          apply eq_total
          intro b hb
          have ne := disj a ha b hb
          rw [hc b a]
          cases h : c a b <;> simp [ne,Ne.symm ne,h]
        _ = _ := by simp [const_total]
    _ = _ := const_total _ _

theorem load_identity (c : Colour) (hc : Symm c) (V : List Nat) (hv : V.Nodup)
    (v : Nat) (mem : v ∈ V) :
    let A := side c true V v
    let B := side c false V v
    localLoad c true V v + localLoad c false V v =
    A.length+B.length+A.length*B.length+
    total A (fun u => (side c true A u).length)+total B (fun u => (side c false B u).length) := by
  dsimp only
  rw [side_load c hc V hv v mem true,side_load c hc V hv v mem false]
  have z := cross_sum c hc (side c true V v) (side c false V v) (by
    intro a ha b hb eq; subst b
    simp [side] at ha hb
    grind)
  omega

end RamseyCore.CoreCover43
