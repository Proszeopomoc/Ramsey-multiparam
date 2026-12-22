import RamseyCore.Anchor43

namespace RamseyCore.CoreCover43

private theorem max_on (A : List Nat) (ne : A ≠ []) (f : Nat → Nat) :
    ∃ a ∈ A, ∀ b ∈ A, f b ≤ f a := by
  induction A with
  | nil => contradiction
  | cons a S ih =>
    by_cases empty : S = []
    · subst S; exact ⟨a,by simp,by simp⟩
    obtain ⟨b,hb,hm⟩ := ih empty
    by_cases h : f a ≤ f b
    · exact ⟨b,by simp [hb],fun z hz => by rcases List.mem_cons.mp hz with rfl|hs; exact h; exact hm z hs⟩
    · exact ⟨a,by simp,fun z hz => by rcases List.mem_cons.mp hz with rfl|hs; exact Nat.le_refl _; have := hm z hs; omega⟩

private theorem strict_count (B : List Nat) (p q : Nat → Bool)
    (sub : ∀ x ∈ B, p x = true → q x = true)
    (extra : ∃ x ∈ B, p x = false ∧ q x = true) : B.countP p < B.countP q := by
  induction B with
  | nil => simp at extra
  | cons a B ih =>
    have inc : ∀ x ∈ B, p x = true → q x = true := fun x hx => sub x (by simp [hx])
    obtain ⟨x,hx,hp,hq⟩ := extra
    rcases List.mem_cons.mp hx with rfl | hx
    · have h := List.countP_mono_left inc
      simp [List.countP_cons,hp,hq]; omega
    · have h := ih inc ⟨x,hx,hp,hq⟩
      have ha := sub a (by simp)
      cases pa : p a <;> cases qa : q a <;> simp_all [List.countP_cons] <;> omega

/-- In a binary matrix with no all-red row and no all-blue column, two
    rows have incomparable sets of red entries. -/
theorem checkerboard (c : Colour) (A B : List Nat) (na : A ≠ [])
    (rows : ∀ a ∈ A, ∃ d ∈ B, c a d = false) (cols : ∀ d ∈ B, ∃ a ∈ A, c a d = true) :
    ∃ a ∈ A, ∃ b ∈ A, ∃ d ∈ B, ∃ e ∈ B,
      c a d = true ∧ c b d = false ∧ c a e = false ∧ c b e = true := by
  obtain ⟨a,ha,hm⟩ := max_on A na (fun y => B.countP (c y))
  obtain ⟨e,he,ae⟩ := rows a ha
  obtain ⟨b,hb,be⟩ := cols e he
  have witness : ∃ d ∈ B, c a d = true ∧ c b d = false := by
    apply Classical.byContradiction
    intro no
    have sub (d : Nat) (hd : d ∈ B) (h : c a d = true) : c b d = true := by
      cases h' : c b d
      · exact False.elim (no ⟨d,hd,h,h'⟩)
      · rfl
    have lt := strict_count B (c a) (c b) sub ⟨e,he,ae,be⟩
    exact (Nat.not_lt_of_ge (hm b hb)) lt
  obtain ⟨d,hd,ad,bd⟩ := witness
  exact ⟨a,ha,b,hb,d,hd,e,he,ad,bd,ae,be⟩

/-- The order on the red 5-cycle is v,a,d,e,b. The other five edges are blue. -/
def Pentagon (c : Colour) (V : List Nat) (v : Nat) : Prop :=
  ∃ a b d e, a ∈ V ∧ b ∈ V ∧ d ∈ V ∧ e ∈ V ∧ [v,a,d,e,b].Nodup ∧
    c v a = true ∧ c a d = true ∧ c d e = true ∧ c b e = true ∧ c v b = true ∧
    c v d = false ∧ c v e = false ∧ c a b = false ∧ c a e = false ∧ c b d = false

theorem pentagon_at_every_vertex (h45 : Ramsey 4 5 25) (c : Colour) (hc : Symm c)
    (V : List Nat) (hv : V.Nodup) (sz : V.length = 43) (hn : ¬ Mono5 c V)
    (v : Nat) (mem : v ∈ V) : Pentagon c V v := by
  obtain ⟨A,B,nA,_,ca,cb,am,bm,rows,cols⟩ := anchor_at_every_vertex h45 c hc V hv sz hn v mem
  have nonempty : A ≠ [] := by intro h; simp [h] at nA
  obtain ⟨a,ha,b,hb,d,hd,e,he,ad,bd,ae,be⟩ := checkerboard c A B nonempty rows cols
  obtain ⟨ma,va,ra⟩ := am a ha
  obtain ⟨mb,vb,rb⟩ := am b hb
  obtain ⟨md,vd,rd⟩ := bm d hd
  obtain ⟨me,ve,re⟩ := bm e he
  have ab : a ≠ b := by grind
  have de : d ≠ e := by grind
  refine ⟨a,b,d,e,ma,mb,md,me,?_,ra,ad,cb.2 d hd e he de,be,rb,rd,re,ca.2 a ha b hb ab,ae,bd⟩
  simp; grind

end RamseyCore.CoreCover43
