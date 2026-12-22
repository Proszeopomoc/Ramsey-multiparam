import RamseyCore.ProfileCertificate

namespace RamseyCore.ProfileCertificate
set_option maxHeartbeats 2000000
def SixFit (g : Old) : Prop :=
  ∃ x : Fin 6 → Profile, (∀ i, Legal g (x i)) ∧
    ∀ i j, i < j → ∃ k, Compatible g (x i) (x j) k

/-- Five classes of pairwise incompatible profiles suffice to block six new vertices. -/
theorem five_classes (g : Old) (ps : List Nat) (t : Tree)
    (pass : check g ps t (fun _ => none) = true) (bucket : Nat → Fin 5)
    (bad : ∀ p ∈ ps, ∀ q ∈ ps, bucket p = bucket q →
      ∀ k, ¬ Compatible g (bit p) (bit q) k) : ¬ SixFit g := by
  rintro ⟨x, single, pairs⟩
  have avail (i : Fin 6) := check_sound g ps t (fun _ => none) (x i) (single i)
    (fun _ _ h => by contradiction) pass
  let p (i : Fin 6) := Classical.choose (avail i)
  have spec (i : Fin 6) : p i ∈ ps ∧ x i = bit (p i) := Classical.choose_spec (avail i)
  have pigeon : ∀ a b c d e f : Fin 5, a=b ∨ a=c ∨ a=d ∨ a=e ∨ a=f ∨ b=c ∨ b=d ∨ b=e ∨ b=f ∨ c=d ∨ c=e ∨ c=f ∨ d=e ∨ d=f ∨ e=f := by decide
  have conflict (i j : Fin 6) (lt : i < j) : bucket (p i) ≠ bucket (p j) := by
    intro eq
    obtain ⟨k, hk⟩ := pairs i j lt
    rw [(spec i).2, (spec j).2] at hk
    exact bad _ (spec i).1 _ (spec j).1 eq k hk
  let f (i : Fin 6) := bucket (p i)
  have h := pigeon (f 0) (f 1) (f 2) (f 3) (f 4) (f 5)
  rcases h with h|h|h|h|h|h|h|h|h|h|h|h|h|h|h
  all_goals exact conflict _ _ (by decide) h


def pairTable (g : Old) (ps : List Nat) (bucket : Nat → Fin 5)
    (w : Fin 5 → Bool → List Triple) : Bool :=
  ps.all (fun p => ps.all (fun q => bucket p != bucket q ||
    [false,true].all (fun k => (w (bucket p) k).any (fun t =>
      three g t k && hits3 (bit p) t k && hits3 (bit q) t k))))

theorem certified_six (g : Old) (ps : List Nat) (t : Tree) (bucket : Nat → Fin 5)
    (w : Fin 5 → Bool → List Triple) (complete : check g ps t (fun _ => none) = true)
    (table : pairTable g ps bucket w = true) : ¬ SixFit g := by
  apply five_classes g ps t complete bucket
  intro p hp q hq eq k hk
  have pair := List.all_eq_true.mp (List.all_eq_true.mp table p hp) q hq
  simp only [eq, bne_self_eq_false, Bool.false_or] at pair
  have both := List.all_eq_true.mp pair k (by cases k <;> simp)
  obtain ⟨tri,_,hit⟩ := List.any_eq_true.mp both
  simp only [Bool.and_eq_true] at hit
  exact hk tri hit.1.1 hit.1.2 hit.2

end RamseyCore.ProfileCertificate
