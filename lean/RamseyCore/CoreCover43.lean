import RamseyCore.Parity

namespace RamseyCore.CoreCover43

abbrev Colour := Nat → Nat → Bool
abbrev Pattern := Fin 37 → Fin 37 → Bool

def Mono5 (c : Colour) (V : List Nat) : Prop :=
  HasRed c V 5 ∨ HasBlue c V 5

/-- An induced labelled copy. Only edges between distinct vertices matter. -/
def Occurs (p : Pattern) (c : Colour) (V : List Nat) : Prop :=
  ∃ f : Fin 37 → Nat, (∀ i, f i ∈ V) ∧
    (∀ i j, f i = f j → i = j) ∧
    ∀ i j, i ≠ j → p i j = c (f i) (f j)

def Covers (family : Pattern → Prop) : Prop :=
  ∀ c, Symm c → ∀ V : List Nat, V.Nodup → V.length = 43 → ¬ Mono5 c V →
    ∃ p, family p ∧ Occurs p c V

def Blocked (p : Pattern) : Prop :=
  ∀ c, Symm c → ∀ V : List Nat, V.Nodup → V.length = 43 →
    Occurs p c V → Mono5 c V

/-- A concrete universal cover: use the first 37 vertices of a 43-list.
    Shrinking this family requires an additional structural argument. -/
theorem symmetric_patterns_cover : Covers (fun p => ∀ i j, p i j = p j i) := by
  intro c hc V hV hlen _
  let f : Fin 37 → Nat := fun i => V[i.val]'(by omega)
  refine ⟨fun i j => c (f i) (f j), fun i j => hc _ _, f, ?_, ?_, ?_⟩
  · intro i
    exact List.getElem_mem ..
  · intro i j h
    apply Fin.ext
    exact (List.Nodup.getElem_inj hV).mp h
  · intro _ _ _
    rfl

theorem upper_of_cover (family : Pattern → Prop) (cover : Covers family)
    (block : ∀ p, family p → Blocked p) : Ramsey 5 5 43 := by
  intro c hc V hV hlen
  let W := V.take 43
  have hw : W.Nodup := List.Nodup.sublist (List.take_sublist ..) hV
  have hl : W.length = 43 := by simp [W, Nat.min_eq_left hlen]
  have hm : Mono5 c W := by
    apply Classical.byContradiction
    intro hn
    obtain ⟨p, hp, ho⟩ := cover c hc W hw hl hn
    exact hn (block p hp c hc W hw hl ho)
  have sub : ∀ x ∈ W, x ∈ V := fun _ hx => List.mem_of_mem_take hx
  rcases hm with ⟨S, hs, hk, hcl⟩ | ⟨S, hs, hk, hcl⟩
  · exact Or.inl ⟨S, fun x hx => sub x (hs x hx), hk, hcl⟩
  · exact Or.inr ⟨S, fun x hx => sub x (hs x hx), hk, hcl⟩

/-- A 21-regular red graph on 43 vertices would have odd degree sum. -/
theorem large_side (c : Colour) (hc : Symm c) (V : List Nat)
    (hV : V.Nodup) (hl : V.length = 43) :
    ∃ v ∈ V, 22 ≤ rdeg c V v ∨ 22 ≤ (V.filter (fun x => x != v && !c v x)).length := by
  apply Classical.byContradiction
  intro hn
  have hd : ∀ v ∈ V, rdeg c V v = 21 := by
    intro v hv
    have hr : ¬ 22 ≤ rdeg c V v := fun h => hn ⟨v, hv, Or.inl h⟩
    have hb : ¬ 22 ≤ (V.filter (fun x => x != v && !c v x)).length :=
      fun h => hn ⟨v, hv, Or.inr h⟩
    have split := red_blue_split c V v
    have size := len_others V hV v hv
    unfold rdeg at hr ⊢
    omega
  obtain ⟨e, he⟩ := handshake c hc V
  rw [sumDeg_const c V V 21 hd, hl] at he
  omega

/-- Conditional only on the off-diagonal upper bound. These three sizes
    cover the larger side at a suitable vertex after exchanging colours. -/
theorem rooted_window (h45 : Ramsey 4 5 25) (c : Colour) (hc : Symm c)
    (V : List Nat) (hV : V.Nodup) (hl : V.length = 43) (hn : ¬ Mono5 c V) :
    ∃ v ∈ V, (22 ≤ rdeg c V v ∧ rdeg c V v ≤ 24) ∨
      (let b := (V.filter (fun x => x != v && !c v x)).length
       22 ≤ b ∧ b ≤ 24) := by
  obtain ⟨v, hv, h | h⟩ := large_side c hc V hV hl
  · have bound := R55_red_degree_window h45 c hc V hV
        (fun hr => hn (Or.inl hr)) (fun hb => hn (Or.inr hb)) v hv
    exact ⟨v, hv, Or.inl ⟨h, Nat.le_of_lt_succ bound⟩⟩
  · have bound := blue_degree_window 4 4 25 (ramsey_symm 4 5 25 h45) c hc V hV
        (fun hr => hn (Or.inl hr)) (fun hb => hn (Or.inr hb)) v hv
    exact ⟨v, hv, Or.inr ⟨h, Nat.le_of_lt_succ bound⟩⟩

end RamseyCore.CoreCover43
