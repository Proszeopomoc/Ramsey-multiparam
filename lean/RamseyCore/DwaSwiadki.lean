import RamseyCore.Maksymalne
import RamseyCore.Czworka

/-!
  Atak na hipotezę C1: dwóch rozłącznych świadków i niebieskie skojarzenie (propozycja GPT po analizie preprintu i `Beta656`;
  sprawdzona i sformalizowana przez Claude, 31.12.2026). Lean 4 core.

  Kontrprzykład do C1: dobre K42, wierzchołek v, zbiór S ⊆ B (niebieskie sąsiedztwo v), |S| ≥ 15, bez czerwonej K4
  (S jest grafem (4,4), bo B nie ma niebieskiej K4).
  * `rozszerz` — S można powiększyć do zbioru maksymalnego względem zawierania (dołożenie dowolnego x ∈ B ∖ S daje czerwoną K4);
  * `istnieje_maks_C1` — jeśli C1 jest fałszywa, to istnieje kontrprzykład, w którym S jest maksymalny i każda niebieska krawędź vx,
    x ∉ S, jest twarda (argument ekstremalny po liczbie niebieskich krawędzi);
  * `dwa_swiadki` — wtedy każdy x ∈ B ∖ S jest czerwono połączony z czerwonym trójkątem T₁ ⊆ A i z czerwonym trójkątem T₂ ⊆ S
    (rozłącznymi, bo A ∩ B = ∅);
  * `skojarzenie_3x3`, `niebieskie_skojarzenie` — między T₁ i T₂ istnieje doskonałe niebieskie skojarzenie (żaden wierzchołek nie jest
    czerwono połączony z całym drugim trójkątem, nie ma czerwonego prostokąta 2×2 — każde z tych dałoby z x czerwoną K5; dalej Hall,
    tu sprawdzone na wszystkich 512 układach).
-/

namespace RamseyCore

/-- niebieskie sąsiedztwo v jako lista -/
def Bl (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) : List Nat := V.filter (fun y => y != v && !red v y)

theorem mem_Bl {red : Nat → Nat → Bool} {V : List Nat} {v y : Nat} :
    y ∈ Bl red V v ↔ y ∈ V ∧ y ≠ v ∧ red v y = false := by
  simp [Bl]

theorem hasRed_zgodne {f g : Nat → Nat → Bool} {S : List Nat} {k : Nat}
    (h : ∀ x ∈ S, ∀ y ∈ S, f x y = g x y) : HasRed f S k → HasRed g S k := by
  rintro ⟨K, hK, hl, hn, hc⟩
  exact ⟨K, hK, hl, hn, fun a ha b hb hab => by rw [← h a (hK a ha) b (hK b hb)]; exact hc a ha b hb hab⟩

/-- powiększanie S do zbioru maksymalnego (względem zawierania) bez czerwonej K4 w ustalonej liście L -/
theorem rozszerz (red : Nat → Nat → Bool) (L : List Nat) : ∀ n (S : List Nat),
    (L.filter (fun y => !decide (y ∈ S))).length = n → S.Nodup → (∀ y ∈ S, y ∈ L) → ¬ HasRed red S 4 →
    ∃ S' : List Nat, S.length ≤ S'.length ∧ S'.Nodup ∧ (∀ y ∈ S', y ∈ L) ∧ ¬ HasRed red S' 4 ∧
      ∀ x ∈ L, x ∉ S' → HasRed red (x :: S') 4 := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro S hn hSn hSL hS4
    by_cases h : ∃ x ∈ L, x ∉ S ∧ ¬ HasRed red (x :: S) 4
    · obtain ⟨x, hxL, hxS, hx4⟩ := h
      have hlt : (L.filter (fun y => !decide (y ∈ x :: S))).length < n := by
        rw [← hn]
        apply filtr_lt _ _ _ x _ _ L hxL
        · intro p hp; simp only [List.mem_cons, Bool.not_eq_true', decide_eq_false_iff_not, not_or] at hp ⊢; exact hp.2
        · simpa using hxS
        · simp
      obtain ⟨S', h1, h2, h3, h4, h5⟩ := ih _ hlt (x :: S) rfl (List.nodup_cons.mpr ⟨hxS, hSn⟩)
        (fun y hy => by rcases List.mem_cons.mp hy with rfl | hy; exact hxL; exact hSL y hy) hx4
      exact ⟨S', by simp at h1; omega, h2, h3, h4, h5⟩
    · refine ⟨S, Nat.le_refl _, hSn, hSL, hS4, fun x hxL hxS => ?_⟩
      apply Classical.byContradiction; intro hx4
      exact h ⟨x, hxL, hxS, hx4⟩

/-- kontrprzykład do C1 w kolorowaniu red: zbiór ≥ 15 wierzchołków niebieskiego sąsiedztwa v bez czerwonej K4 -/
def KontrC1 (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) : Prop :=
  ∃ S : List Nat, S.Nodup ∧ (∀ y ∈ S, y ∈ Bl red V v) ∧ 15 ≤ S.length ∧ ¬ HasRed red S 4

/-- **maksymalny kontrprzykład do C1**: S maksymalny względem zawierania i wszystkie niebieskie krawędzie vx, x ∉ S, twarde -/
theorem istnieje_maks_C1 (V : List Nat) (v : Nat) (hv : v ∈ V) : ∀ n red, Symm red → Dobry red V → licz red V = n →
    KontrC1 red V v →
    ∃ r S, Symm r ∧ Dobry r V ∧ S.Nodup ∧ (∀ y ∈ S, y ∈ Bl r V v) ∧ 15 ≤ S.length ∧ ¬ HasRed r S 4 ∧
      (∀ x ∈ Bl r V v, x ∉ S → HasRed r (x :: S) 4) ∧
      (∀ x ∈ V, x ≠ v → x ∉ S → r v x = false → ¬ Dobry (flip r v x) V) := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro red hs hd hn ⟨S0, h0n, h0B, h0l, h04⟩
    obtain ⟨S, hl, hSn, hSB, hS4, hmax⟩ := rozszerz red (Bl red V v) _ S0 rfl h0n h0B h04
    by_cases hall : ∀ x ∈ V, x ≠ v → x ∉ S → red v x = false → ¬ Dobry (flip red v x) V
    · exact ⟨red, S, hs, hd, hSn, hSB, by omega, hS4, hmax, hall⟩
    · have hex : ∃ x ∈ V, x ≠ v ∧ x ∉ S ∧ red v x = false ∧ Dobry (flip red v x) V := by
        apply Classical.byContradiction; intro hne; apply hall
        intro x hx hxv hxS hr hdob; exact hne ⟨x, hx, hxv, hxS, hr, hdob⟩
      obtain ⟨x, hx, hxv, hxS, hrx, hdob⟩ := hex
      have hzg : ∀ a ∈ S, ∀ b ∈ S, flip red v x a b = red a b := by
        intro a ha b hb
        have hav := (mem_Bl.mp (hSB a ha)).2.1
        apply flip_other
        intro h; rcases h with ⟨h1, _⟩ | ⟨h1, _⟩
        · exact hav h1
        · exact hxS (h1 ▸ ha)
      have hK : KontrC1 (flip red v x) V v := by
        refine ⟨S, hSn, fun y hy => ?_, by omega, fun h => hS4 (hasRed_zgodne hzg h)⟩
        obtain ⟨hyV, hyv, hry⟩ := mem_Bl.mp (hSB y hy)
        refine mem_Bl.mpr ⟨hyV, hyv, ?_⟩
        rw [flip_other (by intro h; rcases h with ⟨_, h2⟩ | ⟨h1, _⟩; exact hxS (h2 ▸ hy); exact hxv h1.symm)]
        exact hry
      have hlt : licz (flip red v x) V < n := hn ▸ licz_flip_lt hs hv hx (Ne.symm hxv) hrx
      exact ih _ hlt (flip red v x) (flip_symm hs v x) hdob rfl hK

/-- **dwóch rozłącznych świadków**: x ∈ B ∖ S z twardą krawędzią vx i S maksymalnym — czerwony trójkąt T₁ ⊆ A oraz T₂ ⊆ S,
    oba czerwono połączone z x (rozłączne, bo T₁ ⊆ A, T₂ ⊆ S ⊆ B) -/
theorem dwa_swiadki {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hr : ¬ HasRed red V 5)
    (hb : ¬ HasBlue red V 5) {v x : Nat} (hxv : x ≠ v) (hxb : red v x = false) {S : List Nat}
    (hS4 : ¬ HasRed red S 4) (_hxS : x ∉ S) (hmax : HasRed red (x :: S) 4) (ht : ¬ Dobry (flip red v x) V) :
    (∃ T : List Nat, T.length = 3 ∧ RedClique red T ∧ (∀ y ∈ T, y ∈ V ∧ red v y = true) ∧ CzerwonoDo red x T) ∧
    (∃ T : List Nat, T.length = 3 ∧ RedClique red T ∧ (∀ y ∈ T, y ∈ S) ∧ CzerwonoDo red x T) := by
  refine ⟨swiadek_z_twardosci hs hr hb hxv hxb ht, ?_⟩
  obtain ⟨K, hK, hKl, hKn, hKc⟩ := hmax
  by_cases hxK : x ∈ K
  · let T := K.erase x
    have hTm : ∀ y ∈ T, y ∈ K ∧ y ≠ x := fun y hy => by
      have h := (List.Nodup.mem_erase_iff hKn).mp hy; exact ⟨h.2, h.1⟩
    refine ⟨T, by simp only [T, List.length_erase_of_mem hxK, hKl], ⟨hKn.erase x, fun a ha b hb' hab =>
      hKc a (hTm a ha).1 b (hTm b hb').1 hab⟩, fun y hy => ?_, ⟨fun h => (hTm x h).2 rfl, fun y hy =>
      hKc x hxK y (hTm y hy).1 (Ne.symm (hTm y hy).2)⟩⟩
    rcases List.mem_cons.mp (hK y (hTm y hy).1) with h | h
    · exact absurd h (hTm y hy).2
    · exact h
  · exfalso; apply hS4
    refine ⟨K, fun y hy => ?_, hKl, hKn, hKc⟩
    rcases List.mem_cons.mp (hK y hy) with h | h
    · exact absurd (h ▸ hy) hxK
    · exact h

/-- **Hall dla 3×3** (sprawdzone na wszystkich 512 układach): jeśli żaden wiersz ani kolumna nie jest cały czerwony (true)
    i nie ma czerwonego prostokąta 2×2, to istnieje permutacja σ z b i σ(i) = false dla każdego i -/
theorem skojarzenie_3x3 : ∀ b11 b12 b13 b21 b22 b23 b31 b32 b33 : Bool,
    (b11 && b12 && b13) = false → (b21 && b22 && b23) = false → (b31 && b32 && b33) = false →
    (b11 && b21 && b31) = false → (b12 && b22 && b32) = false → (b13 && b23 && b33) = false →
    (b11 && b12 && b21 && b22) = false → (b11 && b13 && b21 && b23) = false → (b12 && b13 && b22 && b23) = false →
    (b11 && b12 && b31 && b32) = false → (b11 && b13 && b31 && b33) = false → (b12 && b13 && b32 && b33) = false →
    (b21 && b22 && b31 && b32) = false → (b21 && b23 && b31 && b33) = false → (b22 && b23 && b32 && b33) = false →
    ((!b11 && !b22 && !b33) || (!b11 && !b23 && !b32) || (!b12 && !b21 && !b33) ||
     (!b12 && !b23 && !b31) || (!b13 && !b21 && !b32) || (!b13 && !b22 && !b31)) = true := by
  decide

/-- klika z elementów kliki -/
theorem klika_z {red : Nat → Nat → Bool} {L M : List Nat} (hL : RedClique red L) (hM : M.Nodup) (h : ∀ m ∈ M, m ∈ L) :
    RedClique red M := ⟨hM, fun a ha b hb hab => hL.2 a (h a ha) b (h b hb) hab⟩

/-- zakaz: x czerwony do T₁ ∪ T₂; czerwone kliki P ⊆ T₁, Q ⊆ T₂ z |P| + |Q| = 4 połączone czerwono dałyby z x czerwoną K5 -/
theorem zakaz {red : Nat → Nat → Bool} (hs : Symm red) {V T1 T2 P Q : List Nat} (hr : ¬ HasRed red V 5) {x : Nat}
    (h1 : RedClique red T1) (h2 : RedClique red T2) (hd : ∀ a ∈ T1, a ∉ T2) (hx1 : CzerwonoDo red x T1)
    (hx2 : CzerwonoDo red x T2) (hxV : x ∈ V) (hV1 : ∀ a ∈ T1, a ∈ V) (hV2 : ∀ a ∈ T2, a ∈ V)
    (hPn : P.Nodup) (hQn : Q.Nodup) (hP : ∀ p ∈ P, p ∈ T1) (hQ : ∀ q ∈ Q, q ∈ T2) (hl : P.length + Q.length = 4)
    (hc : ∀ p ∈ P, ∀ q ∈ Q, red p q = true) : False := by
  have hxP : RedClique red (x :: P) := by
    refine ⟨List.nodup_cons.mpr ⟨fun h => hx1.1 (hP x h), hPn⟩, fun a ha b hb hab => ?_⟩
    simp only [List.mem_cons] at ha hb
    rcases ha with rfl | ha <;> rcases hb with rfl | hb
    · exact absurd rfl hab
    · exact hx1.2 b (hP b hb)
    · rw [hs]; exact hx1.2 a (hP a ha)
    · exact h1.2 a (hP a ha) b (hP b hb) hab
  apply hr
  refine sklej_czerwone hs hxP (klika_z h2 hQn hQ) (fun s hs' t ht => ?_) (fun s hs' ht => ?_) (by simp; omega) ?_
  · rcases List.mem_cons.mp hs' with rfl | hs'
    · exact hx2.2 t (hQ t ht)
    · exact hc s hs' t ht
  · rcases List.mem_cons.mp hs' with rfl | hs'
    · exact hx2.1 (hQ s ht)
    · exact hd s (hP s hs') (hQ s ht)
  · intro y hy
    rcases List.mem_append.mp hy with hy | hy
    · rcases List.mem_cons.mp hy with rfl | hy
      · exact hxV
      · exact hV1 y (hP y hy)
    · exact hV2 y (hQ y hy)

/-- **niebieskie skojarzenie**: dla rozłącznych czerwonych trójkątów [a₁,a₂,a₃] i [c₁,c₂,c₃], oba czerwono połączone z x,
    w dobrym kolorowaniu istnieje doskonałe niebieskie skojarzenie aᵢ — c_σ(i) -/
theorem niebieskie_skojarzenie {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hr : ¬ HasRed red V 5) {x : Nat}
    {a1 a2 a3 c1 c2 c3 : Nat} (h1 : RedClique red [a1, a2, a3]) (h2 : RedClique red [c1, c2, c3])
    (hd : ∀ a ∈ [a1, a2, a3], a ∉ [c1, c2, c3]) (hx1 : CzerwonoDo red x [a1, a2, a3]) (hx2 : CzerwonoDo red x [c1, c2, c3])
    (hxV : x ∈ V) (hV1 : ∀ a ∈ [a1, a2, a3], a ∈ V) (hV2 : ∀ a ∈ [c1, c2, c3], a ∈ V) :
    ((!red a1 c1 && !red a2 c2 && !red a3 c3) || (!red a1 c1 && !red a2 c3 && !red a3 c2) ||
     (!red a1 c2 && !red a2 c1 && !red a3 c3) || (!red a1 c2 && !red a2 c3 && !red a3 c1) ||
     (!red a1 c3 && !red a2 c1 && !red a3 c2) || (!red a1 c3 && !red a2 c2 && !red a3 c1)) = true := by
  have n1 := h1.1; have n2 := h2.1
  simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false, not_or] at n1 n2
  obtain ⟨⟨e12, e13⟩, e23, -, -⟩ := n1
  obtain ⟨⟨f12, f13⟩, f23, -, -⟩ := n2
  have F : ∀ (P Q : List Nat), P.Nodup → Q.Nodup → (∀ p ∈ P, p ∈ [a1, a2, a3]) → (∀ q ∈ Q, q ∈ [c1, c2, c3]) →
      P.length + Q.length = 4 → (P.all (fun p => Q.all (fun q => red p q))) = false := by
    intro P Q hPn hQn hP hQ hl
    apply Bool.eq_false_iff.mpr; intro h
    exact zakaz hs hr h1 h2 hd hx1 hx2 hxV hV1 hV2 hPn hQn hP hQ hl
      (fun p hp q hq => List.all_eq_true.mp (List.all_eq_true.mp h p hp) q hq)
  have r1 := F [a1] [c1, c2, c3] (by simp) h2.1 (by intro p hp; simp at hp ⊢; omega) (fun _ h => h) rfl
  have r2 := F [a2] [c1, c2, c3] (by simp) h2.1 (by intro p hp; simp at hp ⊢; omega) (fun _ h => h) rfl
  have r3 := F [a3] [c1, c2, c3] (by simp) h2.1 (by intro p hp; simp at hp ⊢; omega) (fun _ h => h) rfl
  have k1 := F [a1, a2, a3] [c1] h1.1 (by simp) (fun _ h => h) (by intro p hp; simp at hp ⊢; omega) rfl
  have k2 := F [a1, a2, a3] [c2] h1.1 (by simp) (fun _ h => h) (by intro p hp; simp at hp ⊢; omega) rfl
  have k3 := F [a1, a2, a3] [c3] h1.1 (by simp) (fun _ h => h) (by intro p hp; simp at hp ⊢; omega) rfl
  have q1 := F [a1, a2] [c1, c2] (by simp; omega) (by simp; omega) (by intro p hp; simp at hp ⊢; omega) (by intro p hp; simp at hp ⊢; omega) rfl
  have q2 := F [a1, a2] [c1, c3] (by simp; omega) (by simp; omega) (by intro p hp; simp at hp ⊢; omega) (by intro p hp; simp at hp ⊢; omega) rfl
  have q3 := F [a1, a2] [c2, c3] (by simp; omega) (by simp; omega) (by intro p hp; simp at hp ⊢; omega) (by intro p hp; simp at hp ⊢; omega) rfl
  have q4 := F [a1, a3] [c1, c2] (by simp; omega) (by simp; omega) (by intro p hp; simp at hp ⊢; omega) (by intro p hp; simp at hp ⊢; omega) rfl
  have q5 := F [a1, a3] [c1, c3] (by simp; omega) (by simp; omega) (by intro p hp; simp at hp ⊢; omega) (by intro p hp; simp at hp ⊢; omega) rfl
  have q6 := F [a1, a3] [c2, c3] (by simp; omega) (by simp; omega) (by intro p hp; simp at hp ⊢; omega) (by intro p hp; simp at hp ⊢; omega) rfl
  have q7 := F [a2, a3] [c1, c2] (by simp; omega) (by simp; omega) (by intro p hp; simp at hp ⊢; omega) (by intro p hp; simp at hp ⊢; omega) rfl
  have q8 := F [a2, a3] [c1, c3] (by simp; omega) (by simp; omega) (by intro p hp; simp at hp ⊢; omega) (by intro p hp; simp at hp ⊢; omega) rfl
  have q9 := F [a2, a3] [c2, c3] (by simp; omega) (by simp; omega) (by intro p hp; simp at hp ⊢; omega) (by intro p hp; simp at hp ⊢; omega) rfl
  simp only [List.all_cons, List.all_nil, Bool.and_true] at r1 r2 r3 k1 k2 k3 q1 q2 q3 q4 q5 q6 q7 q8 q9
  apply skojarzenie_3x3 <;> simp only [Bool.and_assoc] at * <;> first
    | assumption
    | (rw [Bool.and_comm] at *; assumption)
    | (simp only [Bool.and_comm, Bool.and_left_comm] at *; assumption)

end RamseyCore
