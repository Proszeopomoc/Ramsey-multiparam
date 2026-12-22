import RamseyCore.CoreCover43

namespace RamseyCore.ProfileCertificate

abbrev I37 := Fin 37
abbrev Profile := I37 → Bool
abbrev Old := I37 → I37 → Bool
abbrev Quad := I37 × I37 × I37 × I37
abbrev Triple := I37 × I37 × I37

def four (g : Old) (q : Quad) (k : Bool) : Bool :=
  let (a,b,c,d) := q
  a < b && b < c && c < d && [g a b, g a c, g a d, g b c, g b d, g c d].all (· == k)

def three (g : Old) (q : Triple) (k : Bool) : Bool :=
  let (a,b,c) := q
  a < b && b < c && [g a b, g a c, g b c].all (· == k)

def hits4 (x : Profile) (q : Quad) (k : Bool) : Prop :=
  x q.1 = k ∧ x q.2.1 = k ∧ x q.2.2.1 = k ∧ x q.2.2.2 = k

def hits3 (x : Profile) (q : Triple) (k : Bool) : Bool :=
  [x q.1, x q.2.1, x q.2.2].all (· == k)

def Legal (g : Old) (x : Profile) : Prop :=
  ∀ q k, four g q k = true → ¬ hits4 x q k

inductive Tree where
  | dead (q : Quad) (k : Bool)
  | leaf (p : Nat)
  | split (i : I37) (zero one : Tree)

abbrev Partial := I37 → Option Bool

def put (a : Partial) (i : I37) (k : Bool) : Partial :=
  fun j => if j = i then some k else a j

def Agrees (x : Profile) (a : Partial) : Prop :=
  ∀ i k, a i = some k → x i = k

def bit (p : Nat) : Profile := fun i => p.testBit i.val

def check (g : Old) (ps : List Nat) : Tree → Partial → Bool
  | .dead q k, a => four g q k &&
      [q.1,q.2.1,q.2.2.1,q.2.2.2].all (fun i => a i == some k)
  | .leaf p, a => ps.contains p && decide (∀ i, a i = some (bit p i))
  | .split i z o, a => check g ps z (put a i false) && check g ps o (put a i true)

theorem check_sound (g : Old) (ps : List Nat) (t : Tree) (a : Partial)
    (x : Profile) (ok : Legal g x) (ag : Agrees x a) (pass : check g ps t a = true) :
    ∃ p ∈ ps, x = bit p := by
  induction t generalizing a with
  | dead q k =>
    simp [check, List.all_cons, Bool.and_eq_true] at pass
    obtain ⟨hg, h1, h2, h3, h4⟩ := pass
    exact False.elim (ok q k hg ⟨ag _ k h1, ag _ k h2, ag _ k h3, ag _ k h4⟩)
  | leaf p =>
    simp [check] at pass
    exact ⟨p, pass.1, funext (fun i => ag i _ (pass.2 i))⟩
  | split i z o ihz iho =>
    have h : check g ps z (put a i false) = true ∧ check g ps o (put a i true) = true := by simpa [check] using pass
    have ext : Agrees x (put a i (x i)) := by
      intro j k hj
      by_cases eq : j = i
      · subst j
        simpa [put] using hj
      · exact ag j k (by simpa [put, eq] using hj)
    cases e : x i with
    | false => rw [e] at ext; exact ihz _ ext h.1
    | true => rw [e] at ext; exact iho _ ext h.2

/-- Pair constraints induced by three old vertices and two new ones. -/
def Compatible (g : Old) (x y : Profile) (k : Bool) : Prop :=
  ∀ t, three g t k = true → hits3 x t k = true → hits3 y t k ≠ true

def colour41 (i j : Nat) : Bool :=
  let d := max i j - min i j
  [2,3,4,6,7,9,10,11,15,16].contains (min d (41-d))

/-- The diagonal of the new part is never consulted. -/
def FiveFit (g : Old) : Prop :=
  ∃ x : Fin 5 → Profile, (∀ i, Legal g (x i)) ∧
    ∀ i j, i < j → ∃ k, Compatible g (x i) (x j) k

/-- Four classes of pairwise incompatible profiles suffice to block five new vertices. -/
theorem four_classes (g : Old) (ps : List Nat) (t : Tree)
    (pass : check g ps t (fun _ => none) = true) (bucket : Nat → Fin 4)
    (bad : ∀ p ∈ ps, ∀ q ∈ ps, bucket p = bucket q →
      ∀ k, ¬ Compatible g (bit p) (bit q) k) : ¬ FiveFit g := by
  rintro ⟨x, single, pairs⟩
  have avail (i : Fin 5) := check_sound g ps t (fun _ => none) (x i) (single i)
    (fun _ _ h => by contradiction) pass
  let p (i : Fin 5) := Classical.choose (avail i)
  have spec (i : Fin 5) : p i ∈ ps ∧ x i = bit (p i) := Classical.choose_spec (avail i)
  have pigeon : ∀ a b c d e : Fin 4, a=b ∨ a=c ∨ a=d ∨ a=e ∨ b=c ∨ b=d ∨ b=e ∨ c=d ∨ c=e ∨ d=e := by decide
  have conflict (i j : Fin 5) (lt : i < j) : bucket (p i) ≠ bucket (p j) := by
    intro eq
    obtain ⟨k, hk⟩ := pairs i j lt
    rw [(spec i).2, (spec j).2] at hk
    exact bad _ (spec i).1 _ (spec j).1 eq k hk
  let f (i : Fin 5) := bucket (p i)
  have h := pigeon (f 0) (f 1) (f 2) (f 3) (f 4)
  rcases h with h|h|h|h|h|h|h|h|h|h
  all_goals exact conflict _ _ (by decide) h

end RamseyCore.ProfileCertificate
