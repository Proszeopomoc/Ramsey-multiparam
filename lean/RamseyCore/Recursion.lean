/-
  The "funnel": Erdős–Szekeres recursion and neighbourhood windows,
  proved for every 2-colouring (Lean 4 core only).

  Vertex sets are duplicate-free lists of naturals.
  `Ramsey s t m`: every symmetric 2-colouring of any m vertices
  has a red K_s or a blue K_t (i.e. R(s,t) ≤ m).
-/
namespace RamseyCore

def RedClique (red : Nat → Nat → Bool) (S : List Nat) : Prop :=
  S.Nodup ∧ ∀ x ∈ S, ∀ y ∈ S, x ≠ y → red x y = true

def BlueClique (red : Nat → Nat → Bool) (S : List Nat) : Prop :=
  S.Nodup ∧ ∀ x ∈ S, ∀ y ∈ S, x ≠ y → red x y = false

def Symm (red : Nat → Nat → Bool) : Prop := ∀ x y, red x y = red y x

def HasRed (red : Nat → Nat → Bool) (V : List Nat) (k : Nat) : Prop :=
  ∃ S, (∀ x ∈ S, x ∈ V) ∧ S.length = k ∧ RedClique red S

def HasBlue (red : Nat → Nat → Bool) (V : List Nat) (k : Nat) : Prop :=
  ∃ S, (∀ x ∈ S, x ∈ V) ∧ S.length = k ∧ BlueClique red S

def Ramsey (s t m : Nat) : Prop :=
  ∀ red, Symm red → ∀ V : List Nat, V.Nodup → m ≤ V.length → HasRed red V s ∨ HasBlue red V t

/-! ### List helpers -/

theorem len_split (p : Nat → Bool) (W : List Nat) :
    (W.filter p).length + (W.filter (fun x => !p x)).length = W.length := by
  induction W with
  | nil => rfl
  | cons a W ih => cases h : p a <;> simp [h] <;> omega

theorem nodup_filter (p : Nat → Bool) (W : List Nat) (h : W.Nodup) : (W.filter p).Nodup :=
  List.Nodup.sublist (List.filter_sublist) h

theorem mem_of_mem_filter' {p : Nat → Bool} {W : List Nat} {x : Nat} (h : x ∈ W.filter p) : x ∈ W :=
  (List.mem_filter.mp h).1

/-! ### Base cases -/

theorem ramsey_one_left (t : Nat) : Ramsey 1 t 1 := by
  intro red _ V hV hl
  left
  match V, hl with
  | v :: _, _ =>
    refine ⟨[v], ?_, rfl, ?_, ?_⟩
    · intro x hx; simp at hx; simp [hx]
    · simp
    · intro x hx y hy hxy; simp at hx hy; omega

theorem ramsey_one_right (s : Nat) : Ramsey s 1 1 := by
  intro red _ V hV hl
  right
  match V, hl with
  | v :: _, _ =>
    refine ⟨[v], ?_, rfl, ?_, ?_⟩
    · intro x hx; simp at hx; simp [hx]
    · simp
    · intro x hx y hy hxy; simp at hx hy; omega

/-! ### Extending a clique by one vertex -/

theorem extend_red (red : Nat → Nat → Bool) (hs : Symm red) (v : Nat) (S : List Nat)
    (hS : RedClique red S) (hv : v ∉ S) (hadj : ∀ x ∈ S, red v x = true) :
    RedClique red (v :: S) := by
  refine ⟨List.nodup_cons.mpr ⟨hv, hS.1⟩, ?_⟩
  intro x hx y hy hxy
  simp at hx hy
  rcases hx with rfl | hx <;> rcases hy with rfl | hy
  · exact absurd rfl hxy
  · exact hadj y hy
  · rw [hs]; exact hadj x hx
  · exact hS.2 x hx y hy hxy

theorem extend_blue (red : Nat → Nat → Bool) (hs : Symm red) (v : Nat) (S : List Nat)
    (hS : BlueClique red S) (hv : v ∉ S) (hadj : ∀ x ∈ S, red v x = false) :
    BlueClique red (v :: S) := by
  refine ⟨List.nodup_cons.mpr ⟨hv, hS.1⟩, ?_⟩
  intro x hx y hy hxy
  simp at hx hy
  rcases hx with rfl | hx <;> rcases hy with rfl | hy
  · exact absurd rfl hxy
  · exact hadj y hy
  · rw [hs]; exact hadj x hx
  · exact hS.2 x hx y hy hxy

/-! ### Erdős–Szekeres recursion: R(s+1,t+1) ≤ R(s,t+1) + R(s+1,t) -/

theorem ramsey_step (s t a b : Nat) (ha1 : 1 ≤ a) (ha : Ramsey s (t + 1) a) (hb : Ramsey (s + 1) t b) :
    Ramsey (s + 1) (t + 1) (a + b) := by
  intro red hs V hV hl
  match V, hV, hl with
  | [], _, hl => exfalso; simp at hl; omega
  | v :: W, hV, hl =>
    have hvW : v ∉ W := (List.nodup_cons.mp hV).1
    have hW : W.Nodup := (List.nodup_cons.mp hV).2
    let R := W.filter (fun x => red v x)
    let B := W.filter (fun x => !red v x)
    have hsplit : R.length + B.length = W.length := len_split _ W
    have hlW : a + b ≤ W.length + 1 := by simpa using hl
    by_cases hR : a ≤ R.length
    · rcases ha red hs R (nodup_filter _ W hW) hR with ⟨S, hsub, hlen, hc⟩ | ⟨S, hsub, hlen, hc⟩
      · left
        refine ⟨v :: S, ?_, by simp [hlen], extend_red red hs v S hc ?_ ?_⟩
        · intro x hx; simp at hx
          rcases hx with rfl | hx
          · simp
          · exact List.mem_cons_of_mem _ (mem_of_mem_filter' (hsub x hx))
        · intro hm; exact hvW (mem_of_mem_filter' (hsub v hm))
        · intro x hx; have := (List.mem_filter.mp (hsub x hx)).2; simpa using this
      · right
        exact ⟨S, fun x hx => List.mem_cons_of_mem _ (mem_of_mem_filter' (hsub x hx)), hlen, hc⟩
    · have hB : b ≤ B.length := by omega
      rcases hb red hs B (nodup_filter _ W hW) hB with ⟨S, hsub, hlen, hc⟩ | ⟨S, hsub, hlen, hc⟩
      · left
        exact ⟨S, fun x hx => List.mem_cons_of_mem _ (mem_of_mem_filter' (hsub x hx)), hlen, hc⟩
      · right
        refine ⟨v :: S, ?_, by simp [hlen], extend_blue red hs v S hc ?_ ?_⟩
        · intro x hx; simp at hx
          rcases hx with rfl | hx
          · simp
          · exact List.mem_cons_of_mem _ (mem_of_mem_filter' (hsub x hx))
        · intro hm; exact hvW (mem_of_mem_filter' (hsub v hm))
        · intro x hx; have := (List.mem_filter.mp (hsub x hx)).2; simpa using this

/-! ### Swapping colours -/

theorem ramsey_symm (s t m : Nat) (h : Ramsey s t m) : Ramsey t s m := by
  intro red hs V hV hl
  have hs' : Symm (fun x y => !red x y) := by intro x y; simp [hs x y]
  rcases h (fun x y => !red x y) hs' V hV hl with ⟨S, hsub, hlen, hc⟩ | ⟨S, hsub, hlen, hc⟩
  · right; exact ⟨S, hsub, hlen, hc.1, fun x hx y hy hxy => by simpa using hc.2 x hx y hy hxy⟩
  · left; exact ⟨S, hsub, hlen, hc.1, fun x hx y hy hxy => by simpa using hc.2 x hx y hy hxy⟩

/-! ### First values from the recursion alone -/

theorem ramsey_two (t : Nat) : Ramsey 2 (t + 1) (t + 1) := by
  induction t with
  | zero => exact ramsey_one_right 2
  | succ t ih =>
    have := ramsey_step 1 (t + 1) 1 (t + 1) (by omega) (ramsey_one_left _) ih
    simpa [Nat.add_comm] using this

/-- R(3,3) ≤ 6 -/
theorem R33_le_6 : Ramsey 3 3 6 :=
  ramsey_step 2 2 3 3 (by omega) (ramsey_two 2) (ramsey_symm _ _ _ (ramsey_two 2))

/-- R(3,4) ≤ 10 (the true value 9 needs an extra parity argument) -/
theorem R34_le_10 : Ramsey 3 4 10 :=
  ramsey_step 2 3 4 6 (by omega) (ramsey_two 3) R33_le_6

/-! ### Windows (the funnel), for any colouring without red K_{s+1} and blue K_{t+1} -/

theorem sub_filter {V : List Nat} {p : Nat → Bool} {S : List Nat}
    (h : ∀ x ∈ S, x ∈ V.filter p) : ∀ x ∈ S, x ∈ V :=
  fun x hx => mem_of_mem_filter' (h x hx)

/-- red degree window: fewer than R(s, t+1) red neighbours -/
theorem red_degree_window (s t a : Nat) (ha : Ramsey s (t + 1) a)
    (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hr : ¬ HasRed red V (s + 1)) (hb : ¬ HasBlue red V (t + 1)) (v : Nat) (hv : v ∈ V) :
    (V.filter (fun x => x != v && red v x)).length < a := by
  apply Nat.lt_of_not_le
  intro hle
  rcases ha red hs _ (nodup_filter _ V hV) hle with ⟨S, hsub, hlen, hc⟩ | ⟨S, hsub, hlen, hc⟩
  · apply hr
    refine ⟨v :: S, ?_, by simp [hlen], extend_red red hs v S hc ?_ ?_⟩
    · intro x hx; simp at hx; rcases hx with rfl | hx
      · exact hv
      · exact sub_filter hsub x hx
    · intro hm; have := (List.mem_filter.mp (hsub v hm)).2; simp at this
    · intro x hx; have := (List.mem_filter.mp (hsub x hx)).2; simp at this; exact this.2
  · exact hb ⟨S, sub_filter hsub, hlen, hc⟩

/-- blue degree window: fewer than R(s+1, t) blue neighbours -/
theorem blue_degree_window (s t b : Nat) (hb' : Ramsey (s + 1) t b)
    (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hr : ¬ HasRed red V (s + 1)) (hb : ¬ HasBlue red V (t + 1)) (v : Nat) (hv : v ∈ V) :
    (V.filter (fun x => x != v && !red v x)).length < b := by
  apply Nat.lt_of_not_le
  intro hle
  rcases hb' red hs _ (nodup_filter _ V hV) hle with ⟨S, hsub, hlen, hc⟩ | ⟨S, hsub, hlen, hc⟩
  · exact hr ⟨S, sub_filter hsub, hlen, hc⟩
  · apply hb
    refine ⟨v :: S, ?_, by simp [hlen], extend_blue red hs v S hc ?_ ?_⟩
    · intro x hx; simp at hx; rcases hx with rfl | hx
      · exact hv
      · exact sub_filter hsub x hx
    · intro hm; have := (List.mem_filter.mp (hsub v hm)).2; simp at this
    · intro x hx; have := (List.mem_filter.mp (hsub x hx)).2; simp at this; exact this.2

/-- red edge window: a red edge uv has fewer than R(s-1, t+1) common red neighbours
    (stated with s+2 so that s+2 is the forbidden red clique size) -/
theorem red_edge_window (s t c : Nat) (hc : Ramsey s (t + 1) c)
    (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hr : ¬ HasRed red V (s + 2)) (hb : ¬ HasBlue red V (t + 1))
    (u v : Nat) (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v) (hred : red u v = true) :
    (V.filter (fun x => x != u && x != v && red u x && red v x)).length < c := by
  apply Nat.lt_of_not_le
  intro hle
  rcases hc red hs _ (nodup_filter _ V hV) hle with ⟨S, hsub, hlen, hcl⟩ | ⟨S, hsub, hlen, hcl⟩
  · apply hr
    have hmem : ∀ x ∈ S, x ≠ u ∧ x ≠ v ∧ red u x = true ∧ red v x = true := by
      intro x hx; have := (List.mem_filter.mp (hsub x hx)).2; simp at this
      exact ⟨this.1.1.1, this.1.1.2, this.1.2, this.2⟩
    have h1 : RedClique red (v :: S) :=
      extend_red red hs v S hcl (fun hm => (hmem v hm).2.1 rfl) (fun x hx => (hmem x hx).2.2.2)
    have h2 : RedClique red (u :: v :: S) := by
      apply extend_red red hs u (v :: S) h1
      · intro hm; simp at hm; rcases hm with h | h
        · exact huv h
        · exact (hmem u h).1 rfl
      · intro x hx; simp at hx; rcases hx with rfl | hx
        · exact hred
        · exact (hmem x hx).2.2.1
    refine ⟨u :: v :: S, ?_, by simp [hlen], h2⟩
    intro x hx; simp at hx; rcases hx with rfl | rfl | hx
    · exact hu
    · exact hv
    · exact sub_filter hsub x hx
  · exact hb ⟨S, sub_filter hsub, hlen, hcl⟩

/-! ### Consequences for (5,5)-colourings -/

/-- R(3,5) ≤ 15 from the recursion alone (true value 14) -/
theorem R35_le_15 : Ramsey 3 5 15 :=
  ramsey_step 2 4 5 10 (by omega) (ramsey_two 4) (ramsey_symm _ _ _ (ramsey_symm _ _ _ R34_le_10))

/-- In any colouring with no red K5 and no blue K5, every red edge has
    at most 14 common red neighbours (unconditional). -/
theorem R55_red_edge_window (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5)
    (u v : Nat) (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v) (hred : red u v = true) :
    (V.filter (fun x => x != u && x != v && red u x && red v x)).length < 15 :=
  red_edge_window 3 4 15 R35_le_15 red hs V hV hr hb u v hu hv huv hred

/-- Conditional on R(4,5) ≤ 25 (McKay–Radziszowski 1995, computer proof, not formalised here):
    in any colouring of V with no red K5 and no blue K5, every red degree is at most 24. -/
theorem R55_red_degree_window (h45 : Ramsey 4 5 25)
    (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) (v : Nat) (hv : v ∈ V) :
    (V.filter (fun x => x != v && red v x)).length < 25 :=
  red_degree_window 4 4 25 h45 red hs V hV hr hb v hv

/-- Conditional on R(4,5) ≤ 25: R(5,5) ≤ 50 (the classical bound). -/
theorem R55_le_50_of_R45 (h45 : Ramsey 4 5 25) : Ramsey 5 5 50 :=
  ramsey_step 4 4 25 25 (by omega) h45 (ramsey_symm _ _ _ h45)

end RamseyCore
