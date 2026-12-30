import RamseyCore.Ext656

/-!
  Pełność lokalna wokół 6 zarodków katalogu (5,5,42) (Claude, 31.12.2026, na prośbę M. Machury).

  Dla każdego z 6 zarodków (po jednym na składową zmian miękkich krawędzi; klasy 0, 23, 25, 39, 173, 190 pliku
  `r55ext/kat.txt`) bierzemy jego krawędzie wolne (gwiazdki wybielania, ≤ 8). Twierdzenie `lokalna`: każde dobre kolorowanie
  42 wierzchołków, które zgadza się z zarodkiem poza krawędziami wolnymi, jest izomorficzne z jednym z 656 grafów katalogu.
  To dokładnie zdanie „klaster zarodka = Ind(H) i cały jest w katalogu” (twierdzenie A2 z `Rdzen` plus obliczenie).
  Dane: `r55lok/dane.txt` (generator `r55lok/gen.py`): dla każdego z 2^k podzbiorów X krawędzi wolnych albo świadek
  jednobarwnej K5 (172 razy), albo permutacja-izomorfizm z grafem katalogu (360 razy). Każdy wiersz sprawdza Lean
  (`native_decide`, więc zależność od `Lean.ofReduceBool`). Sześć kostek obejmuje wszystkie 328 klas.

  To jest słabe w porównaniu z wynikiem Lieby'ego–McKaya (brak wspólnych podgrafów na 37 wierzchołkach): wyklucza tylko
  grafy zgadzające się z zarodkiem na wszystkich jego krawędziach zamrożonych.
-/

namespace RamseyCore.Lokalna656
open RamseyCore RamseyCore.Ext656

def daneStr : String := include_str "../r55lok/dane.txt"
def linie : List (List String) :=
  ((daneStr.splitOn "\n").filter (· ≠ "")).map fun l => (l.splitOn " ").filter (· ≠ "")

def parsePara (s : String) : Nat × Nat :=
  match s.splitOn "-" with
  | [a, b] => (a.toNat!, b.toNat!)
  | _ => (0, 0)

/-- zarodek numer `s`: (indeks w katalogu, krawędzie wolne) -/
def zarodek (s : Nat) : Nat × List (Nat × Nat) :=
  match linie.find? (fun l => l.take 2 == ["S", toString s]) with
  | some (_ :: _ :: k :: F) => (k.toNat!, F.map parsePara)
  | _ => (0, [])

def bity (X : List Bool) : String := String.ofList (X.map fun b => if b then '1' else '0')

inductive Rek
  | z (kol : Bool) (S : List Nat)
  | i (m : Nat) (p : List Nat)
  | brak

def rek (s : Nat) (X : List Bool) : Rek :=
  match linie.find? (fun l => l.take 3 == ["X", toString s, bity X]) with
  | some (_ :: _ :: _ :: "Z" :: kol :: S) => .z (kol == "1") (S.map String.toNat!)
  | some (_ :: _ :: _ :: "I" :: m :: p) => .i m.toNat! (p.map String.toNat!)
  | _ => .brak

/-- para {a,b} jest krawędzią wolną -/
def naF (F : List (Nat × Nat)) (a b : Nat) : Bool :=
  F.any fun q => (q.1 == a && q.2 == b) || (q.1 == b && q.2 == a)

/-- kolorowanie po zmianie krawędzi wolnych wybranych przez `X` -/
def przel (col : Nat → Nat → Bool) (F : List (Nat × Nat)) (X : List Bool) (a b : Nat) : Bool :=
  if (F.zip X).any (fun q => q.2 && ((q.1.1 == a && q.1.2 == b) || (q.1.1 == b && q.1.2 == a))) then !col a b
  else col a b

def zOK (col : Nat → Nat → Bool) (S : List Nat) (kol : Bool) : Bool :=
  S.length == 5 && S.all (· < 42) && decide S.Nodup && S.all fun x => S.all fun y => x == y || col x y == kol

def iOK (col : Nat → Nat → Bool) (m : Nat) (p : List Nat) : Bool :=
  decide (m < 656) && p.length == 42 && p.all (· < 42) && decide p.Nodup &&
    (List.range 42).all fun i => (List.range 42).all fun j => i == j || col (p.getD i 0) (p.getD j 0) == cat m i j

def okR (col : Nat → Nat → Bool) : Rek → Bool
  | .z kol S => zOK col S kol
  | .i m p => iOK col m p
  | .brak => false

def okX (s : Nat) (X : List Bool) : Bool := okR (przel (cat (zarodek s).1) (zarodek s).2 X) (rek s X)

def allLists : Nat → List (List Bool)
  | 0 => [[]]
  | k + 1 => (allLists k).flatMap fun l => [false :: l, true :: l]

theorem mem_allLists : ∀ l : List Bool, l ∈ allLists l.length
  | [] => by simp [allLists]
  | b :: l => by
    simp only [allLists, List.length_cons, List.mem_flatMap, List.mem_cons, List.not_mem_nil, or_false]
    exact ⟨l, mem_allLists l, by cases b <;> simp⟩

/-- część obliczeniowa: 6 zarodków, wszystkie 532 podzbiory krawędzi wolnych -/
theorem wszystko : (List.range 6).all (fun s => (allLists (zarodek s).2.length).all (okX s)) = true := by
  native_decide

theorem zip_map_snd {F : List (Nat × Nat)} {f : Nat × Nat → Bool} {q : (Nat × Nat) × Bool}
    (h : q ∈ F.zip (F.map f)) : q.2 = f q.1 := by
  induction F with
  | nil => simp at h
  | cons a F ih =>
    simp only [List.map_cons, List.zip_cons_cons, List.mem_cons] at h
    rcases h with h | h
    · subst h; rfl
    · exact ih h

theorem mem_zip_map {F : List (Nat × Nat)} {f : Nat × Nat → Bool} {q : Nat × Nat} (h : q ∈ F) :
    (q, f q) ∈ F.zip (F.map f) := by
  induction F with
  | nil => simp at h
  | cons a F ih =>
    simp only [List.map_cons, List.zip_cons_cons, List.mem_cons] at h ⊢
    rcases h with h | h
    · left; subst h; rfl
    · right; exact ih h

/-- **Pełność lokalna.** Dobre kolorowanie zgodne z zarodkiem poza jego krawędziami wolnymi jest w katalogu. -/
theorem lokalna (s : Nat) (hs : s < 6) (red : Nat → Nat → Bool) (hsym : Symm red)
    (hzg : ∀ a b, a < 42 → b < 42 → a ≠ b → naF (zarodek s).2 a b = false → red a b = cat (zarodek s).1 a b)
    (hr : ¬ HasRed red (List.range 42) 5) (hb : ¬ HasBlue red (List.range 42) 5) :
    ∃ m, m < 656 ∧ ∃ g : Nat → Nat, (∀ i, i < 42 → g i < 42) ∧
      (∀ i j, i < 42 → j < 42 → g i = g j → i = j) ∧
      (∀ i j, i < 42 → j < 42 → i ≠ j → red (g i) (g j) = cat m i j) := by
  generalize hk : (zarodek s).1 = k at hzg
  generalize hF : (zarodek s).2 = F at hzg
  let f : Nat × Nat → Bool := fun q => red q.1 q.2 != cat k q.1 q.2
  let X := F.map f
  have hcs := cat_symm k
  -- red = przel na parach różnych
  have heq : ∀ a b, a < 42 → b < 42 → a ≠ b → red a b = przel (cat k) F X a b := by
    intro a b ha hb' hab
    unfold przel
    split
    · rename_i h
      obtain ⟨q, hq, hc⟩ := List.any_eq_true.mp h
      have h2 := zip_map_snd hq
      simp only [Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq] at hc
      obtain ⟨hx, hm⟩ := hc
      rw [h2] at hx
      simp only [f, bne_iff_ne, ne_eq] at hx
      rcases hm with ⟨h1, h2'⟩ | ⟨h1, h2'⟩
      · rw [h1, h2'] at hx; revert hx; cases red a b <;> cases cat k a b <;> simp
      · rw [h1, h2', hsym b a, hcs b a] at hx; revert hx; cases red a b <;> cases cat k a b <;> simp
    · rename_i h
      by_cases hn : naF F a b = true
      · obtain ⟨q, hq, hm⟩ := List.any_eq_true.mp hn
        have hz := mem_zip_map (f := f) hq
        have hnot : ¬ (f q && ((q.1 == a && q.2 == b) || (q.1 == b && q.2 == a))) = true := by
          intro hh; exact h (List.any_eq_true.mpr ⟨_, hz, hh⟩)
        have hmm : ((q.1 == a && q.2 == b) || (q.1 == b && q.2 == a)) = true := hm
        rw [hmm, Bool.and_true] at hnot
        simp only [f, bne_iff_ne, ne_eq, Decidable.not_not] at hnot
        simp only [Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at hmm
        rcases hmm with ⟨h1, h2'⟩ | ⟨h1, h2'⟩
        · rw [h1, h2'] at hnot; exact hnot
        · rw [h1, h2', hsym b a, hcs b a] at hnot; exact hnot
      · exact hzg a b ha hb' hab (by simpa using hn)
  have hX : X ∈ allLists F.length := by
    have := mem_allLists X
    simpa [X] using this
  have hok : okX s X = true := by
    have := wszystko
    simp only [List.all_eq_true, List.mem_range] at this
    have h1 := this s hs
    rw [hF] at h1
    exact h1 X hX
  unfold okX at hok
  rw [hk, hF] at hok
  generalize rek s X = r at hok
  cases r with
  | brak => simp [okR] at hok
  | z kol S =>
    exfalso
    simp only [okR, zOK, Bool.and_eq_true, beq_iff_eq, List.all_eq_true, decide_eq_true_eq, Bool.or_eq_true] at hok
    obtain ⟨⟨⟨hl, hlt⟩, hnd⟩, hc⟩ := hok
    have hcol : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → red x y = kol := by
      intro x hx y hy hxy
      rw [heq x y (hlt x hx) (hlt y hy) hxy]
      rcases hc x hx y hy with h | h
      · exact absurd h hxy
      · exact h
    have hsub : ∀ x ∈ S, x ∈ List.range 42 := fun x hx => List.mem_range.mpr (hlt x hx)
    cases kol with
    | true => exact hr ⟨S, hsub, hl, hnd, hcol⟩
    | false => exact hb ⟨S, hsub, hl, hnd, hcol⟩
  | i m p =>
    simp only [okR, iOK, Bool.and_eq_true, beq_iff_eq, List.all_eq_true, decide_eq_true_eq, List.mem_range,
      Bool.or_eq_true] at hok
    obtain ⟨⟨⟨⟨hm, hl⟩, hlt⟩, hnd⟩, hc⟩ := hok
    have hget : ∀ i (hi : i < 42), p.getD i 0 = p[i]'(by rw [hl]; exact hi) := fun i hi => by
      simp [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem (show i < p.length by omega)]
    refine ⟨m, hm, fun i => p.getD i 0, fun i hi => ?_, fun i j hi hj h => ?_, fun i j hi hj hij => ?_⟩
    · show p.getD i 0 < 42
      rw [hget i hi]; exact hlt _ (List.getElem_mem _)
    · change p.getD i 0 = p.getD j 0 at h
      rw [hget i hi, hget j hj] at h
      exact (List.Nodup.getElem_inj hnd).mp h
    · show red (p.getD i 0) (p.getD j 0) = cat m i j
      have hne : p.getD i 0 ≠ p.getD j 0 := by
        intro h; rw [hget i hi, hget j hj] at h
        exact hij ((List.Nodup.getElem_inj hnd).mp h)
      have hlt' : ∀ k, k < 42 → p.getD k 0 < 42 := fun k hk => by rw [hget k hk]; exact hlt _ (List.getElem_mem _)
      rw [heq _ _ (hlt' i hi) (hlt' j hj) hne]
      rcases hc i hi j hj with h | h
      · exact absurd h hij
      · exact h

end RamseyCore.Lokalna656
