import Mathlib

/-!
  Ramsey jako problem spełnialności w języku Mathlib (Claude, 28.12.2026).

  Łączy trzy części Mathlib:
  * `ValuedCSP` (M. Dvořák): szablon i instancja problemu CSP z kosztami,
  * `SimpleGraph.CliqueFree`: grafy bez klik,
  * `Polynomial`: funkcja podziału.

  Zmienne: krawędzie `Sym2 (Fin n)` (przekątne s(a,a) nie mają znaczenia), dziedzina `Bool` (true = czerwona).
  Koszt (energia): liczba jednokolorowych kopii K_s w czerwieni i K_t w błękicie (liczonych z porządkiem wierzchołków).

  Wyniki:
  * `eval_eq_zero_iff`: energia 0 ⇔ kolorowanie dobre (czerwony graf bez K_s, niebieski bez K_t);
  * `good_isOptimum`: dobre kolorowania to optima instancji CSP;
  * `frozen_iff`: zamrożona zmienna (Zdeborová–Mézard) ⇔ zmiana koloru krawędzi psuje kolorowanie;
  * `Z_eval_zero_eq_zero_iff`: funkcja podziału ma zero w q = 0 ⇔ nie ma dobrego kolorowania, czyli n ≥ R(s,t).
-/

open Finset

namespace RamseyMathlib

variable {n : ℕ}

/-- kolorowanie krawędzi K_n -/
abbrev Colouring (n : ℕ) := Sym2 (Fin n) → Bool

/-- graf krawędzi koloru c -/
def colourGraph (x : Colouring n) (c : Bool) : SimpleGraph (Fin n) where
  Adj a b := a ≠ b ∧ x s(a, b) = c
  symm := ⟨fun a b h => ⟨h.1.symm, by rw [Sym2.eq_swap]; exact h.2⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

/-- dobre (s,t)-kolorowanie: czerwony graf bez K_s, niebieski bez K_t -/
def Good (s t : ℕ) (x : Colouring n) : Prop :=
  (colourGraph x true).CliqueFree s ∧ (colourGraph x false).CliqueFree t

/-- wierzchołki S tworzą jednokolorową (koloru c) kopię K_k -/
def MonoAt (x : Colouring n) (c : Bool) {k : ℕ} (S : Fin k ↪ Fin n) : Prop :=
  ∀ i j, i ≠ j → x s(S i, S j) = c

theorem exists_mono_iff (x : Colouring n) (c : Bool) (k : ℕ) :
    (∃ S : Fin k ↪ Fin n, MonoAt x c S) ↔ ¬ (colourGraph x c).CliqueFree k := by
  constructor
  · rintro ⟨S, hS⟩ hfree
    apply hfree (univ.map S)
    rw [SimpleGraph.isNClique_iff]
    refine ⟨?_, by simp⟩
    intro a ha b hb hab
    simp only [Finset.coe_map, Finset.coe_univ, Set.image_univ, Set.mem_range] at ha hb
    obtain ⟨i, rfl⟩ := ha
    obtain ⟨j, rfl⟩ := hb
    exact ⟨hab, hS i j (fun h => hab (congrArg S h))⟩
  · intro h
    simp only [SimpleGraph.CliqueFree, not_forall, not_not] at h
    obtain ⟨T, hT⟩ := h
    rw [SimpleGraph.isNClique_iff] at hT
    obtain ⟨hcl, hcard⟩ := hT
    refine ⟨(T.orderEmbOfFin hcard).toEmbedding, ?_⟩
    intro i j hij
    have hi := T.orderEmbOfFin_mem hcard i
    have hj := T.orderEmbOfFin_mem hcard j
    have hne : T.orderEmbOfFin hcard i ≠ T.orderEmbOfFin hcard j :=
      fun h => hij ((T.orderEmbOfFin hcard).injective h)
    exact (hcl hi hj hne).2

theorem good_iff (s t : ℕ) (x : Colouring n) :
    Good s t x ↔ (∀ S : Fin s ↪ Fin n, ¬ MonoAt x true S) ∧ (∀ S : Fin t ↪ Fin n, ¬ MonoAt x false S) := by
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨fun S hS => (exists_mono_iff x true s).1 ⟨S, hS⟩ h1,
      fun S hS => (exists_mono_iff x false t).1 ⟨S, hS⟩ h2⟩
  · rintro ⟨h1, h2⟩
    refine ⟨?_, ?_⟩
    · by_contra h
      obtain ⟨S, hS⟩ := (exists_mono_iff x true s).2 h
      exact h1 S hS
    · by_contra h
      obtain ⟨S, hS⟩ := (exists_mono_iff x false t).2 h
      exact h2 S hS

/-! ### Szablon i instancja VCSP -/

/-- koszt kliki: 1, gdy wszystkie krawędzie (i,j), i ≠ j, mają kolor c -/
def cost (k : ℕ) (c : Bool) (y : Fin (k * k) → Bool) : ℕ :=
  if ∀ i j : Fin k, i ≠ j → y (finProdFinEquiv (i, j)) = c then 1 else 0

/-- szablon Ramseya (s,t): koszt czerwonej K_s i koszt niebieskiej K_t -/
def template (s t : ℕ) : ValuedCSP Bool ℕ := {⟨s * s, cost s true⟩, ⟨t * t, cost t false⟩}

theorem red_mem (s t : ℕ) : (⟨s * s, cost s true⟩ : Σ m : ℕ, (Fin m → Bool) → ℕ) ∈ template s t :=
  Set.mem_insert _ _

theorem blue_mem (s t : ℕ) : (⟨t * t, cost t false⟩ : Σ m : ℕ, (Fin m → Bool) → ℕ) ∈ template s t :=
  Set.mem_insert_of_mem _ rfl

/-- składnik instancji: kopia K_k na wierzchołkach S -/
def term (s t : ℕ) {k : ℕ} (c : Bool)
    (hk : (⟨k * k, cost k c⟩ : Σ m : ℕ, (Fin m → Bool) → ℕ) ∈ template s t)
    (S : Fin k ↪ Fin n) : (template s t).Term (Sym2 (Fin n)) where
  n := k * k
  f := cost k c
  inΓ := hk
  app := fun p => s(S (finProdFinEquiv.symm p).1, S (finProdFinEquiv.symm p).2)

/-- instancja Ramseya na K_n: wszystkie kopie K_s (czerwone) i K_t (niebieskie) -/
noncomputable def inst (n s t : ℕ) : (template s t).Instance (Sym2 (Fin n)) :=
  (univ : Finset (Fin s ↪ Fin n)).val.map (term s t true (red_mem s t)) +
  (univ : Finset (Fin t ↪ Fin n)).val.map (term s t false (blue_mem s t))

instance (x : Colouring n) (c : Bool) {k : ℕ} (S : Fin k ↪ Fin n) : Decidable (MonoAt x c S) := by
  unfold MonoAt; infer_instance

theorem term_eval (s t : ℕ) {k : ℕ} (c : Bool) (hk) (S : Fin k ↪ Fin n) (x : Colouring n) :
    (term s t c hk S).evalSolution x = if MonoAt x c S then 1 else 0 := by
  simp only [ValuedCSP.Term.evalSolution, term, cost, Function.comp_apply, Equiv.symm_apply_apply]
  rfl

/-- energia zero ⇔ dobre kolorowanie -/
theorem eval_eq_zero_iff (s t : ℕ) (x : Colouring n) :
    (inst n s t).evalSolution x = 0 ↔ Good s t x := by
  rw [good_iff]
  unfold ValuedCSP.Instance.evalSolution inst
  rw [Multiset.map_add, Multiset.sum_add, Nat.add_eq_zero_iff, Multiset.map_map, Multiset.map_map,
    Multiset.sum_eq_zero_iff, Multiset.sum_eq_zero_iff]
  simp [term_eval]

/-- dobre kolorowania to optima instancji -/
theorem good_isOptimum {s t : ℕ} {x : Colouring n} (h : Good s t x) :
    (inst n s t).IsOptimumSolution x := fun y => by
  rw [(eval_eq_zero_iff s t x).2 h]; exact Nat.zero_le _

/-! ### Zamrożenie (Zdeborová–Mézard) w języku VCSP -/

/-- zmienna v jest zamrożona w rozwiązaniu x: każda zmiana jej wartości podnosi koszt -/
def FrozenVar {D ι : Type*} [DecidableEq ι] {Γ : ValuedCSP D ℕ} (I : Γ.Instance ι) (x : ι → D) (v : ι) :
    Prop :=
  ∀ d, d ≠ x v → I.evalSolution x < I.evalSolution (Function.update x v d)

/-- w dobrym kolorowaniu krawędź jest zamrożona ⇔ zmiana jej koloru psuje kolorowanie -/
theorem frozen_iff {s t : ℕ} {x : Colouring n} (h : Good s t x) (e : Sym2 (Fin n)) :
    FrozenVar (inst n s t) x e ↔ ¬ Good s t (Function.update x e (!x e)) := by
  unfold FrozenVar
  rw [(eval_eq_zero_iff s t x).2 h]
  constructor
  · intro hf hg
    have := hf (!x e) (by cases x e <;> simp)
    rw [(eval_eq_zero_iff s t _).2 hg] at this
    exact lt_irrefl _ this
  · intro hng d hd
    have hd' : d = !x e := by
      cases hx : x e <;> cases d <;> simp_all
    subst hd'
    apply Nat.pos_of_ne_zero
    intro h0
    exact hng ((eval_eq_zero_iff s t _).1 h0)

/-- rozwiązanie izolowane: dobre, a każda prawdziwa krawędź zamrożona -/
def Isolated (s t : ℕ) (x : Colouring n) : Prop :=
  Good s t x ∧ ∀ e : Sym2 (Fin n), ¬ e.IsDiag → FrozenVar (inst n s t) x e

/-! ### Funkcja podziału -/

/-- Z(q) = Σ_x q^{E(x)}: wielomian liczący kolorowania według liczby jednokolorowych klik -/
noncomputable def Z (n s t : ℕ) : Polynomial ℕ :=
  ∑ x : Colouring n, Polynomial.X ^ ((inst n s t).evalSolution x)

/-- Z(0) = liczba kolorowań o energii 0 -/
theorem Z_eval_zero (n s t : ℕ) :
    (Z n s t).eval 0 = (univ.filter (fun x : Colouring n => (inst n s t).evalSolution x = 0)).card := by
  simp only [Z, Polynomial.eval_finsetSum, Polynomial.eval_pow, Polynomial.eval_X, zero_pow_eq]
  rw [Finset.sum_boole]
  simp

/-- zero funkcji podziału w q = 0 ⇔ brak dobrego kolorowania ⇔ R(s,t) ≤ n -/
theorem Z_eval_zero_eq_zero_iff (n s t : ℕ) :
    (Z n s t).eval 0 = 0 ↔ ∀ x : Colouring n, ¬ Good s t x := by
  rw [Z_eval_zero, Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  simp [eval_eq_zero_iff]

end RamseyMathlib
