import RamseyCore.ZeroLadunek

/-!
  Trzy kolory (Claude, 28.12.2026), Lean 4 core.

  R(3,3,3) = 17 i zamrożenie dla trzech kolorów:
  * w kolorowaniu bez jednokolorowego trójkąta każde sąsiedztwo w kolorze i ma ≤ 5 wierzchołków (bo R(3,3) = 6),
  * na 16 wierzchołkach 15 = 5 + 5 + 5 wymusza stopień dokładnie 5 w każdym kolorze,
  * przekolorowanie jednej krawędzi zmienia stopień jej końca w starym kolorze o 1,
  więc **każde** dobre 3-kolorowanie K16 jest rozwiązaniem izolowanym (to rekurencja R(3,3,3) ≤ 3(R(3,3)−1) + 2,
  ciasna, czyli „ładunek zero” dla trzech kolorów). Na 17 wierzchołkach 16 > 15, więc dobrego kolorowania nie ma.
  Świadek dla 16: kolor pary {x,y} to log_g(x ⊕ y) mod 3 w ciele GF(16) = F2[x]/(x⁴+x+1) (Greenwood–Gleason 1955).
-/

namespace RamseyCore

/-- jednokolorowy trójkąt w kolorowaniu c : Nat → Nat → Nat na liście V -/
def MonoTri (c : Nat → Nat → Nat) (V : List Nat) : Prop :=
  ∃ x ∈ V, ∃ y ∈ V, ∃ z ∈ V, x ≠ y ∧ x ≠ z ∧ y ≠ z ∧ c x y = c x z ∧ c x y = c y z

def Symm3 (c : Nat → Nat → Nat) : Prop := ∀ x y, c x y = c y x
def Range3 (c : Nat → Nat → Nat) : Prop := ∀ x y, c x y < 3

/-- wskaźnik koloru i jako kolorowanie dwukolorowe -/
def ind (c : Nat → Nat → Nat) (i : Nat) (x y : Nat) : Bool := c x y == i

theorem ind_symm {c : Nat → Nat → Nat} (hs : Symm3 c) (i : Nat) : Symm (ind c i) := by
  intro x y; simp [ind, hs x y]

theorem mem_nbhd {c : Nat → Nat → Nat} {V : List Nat} {v i x : Nat} (h : x ∈ redNbhd (ind c i) V v) :
    x ∈ V ∧ x ≠ v ∧ c v x = i := by
  simp [redNbhd, ind] at h
  exact ⟨h.1, h.2.1, h.2.2⟩

/-- trzy różne elementy listy długości 3 -/
theorem three_of_len {S : List Nat} (hS : S.Nodup) (hl : S.length = 3) :
    ∃ x y z, S = [x, y, z] ∧ x ≠ y ∧ x ≠ z ∧ y ≠ z := by
  match S, hl with
  | [x, y, z], _ =>
    simp at hS
    exact ⟨x, y, z, rfl, hS.1.1, hS.1.2, hS.2⟩

/-- sąsiedztwo w kolorze i ma co najwyżej 5 wierzchołków -/
theorem deg3_le_5 (c : Nat → Nat → Nat) (hs : Symm3 c) (hr : Range3 c) (V : List Nat) (hV : V.Nodup)
    (hno : ¬ MonoTri c V) (v : Nat) (hv : v ∈ V) (i : Nat) (hi : i < 3) :
    (redNbhd (ind c i) V v).length ≤ 5 := by
  apply Classical.byContradiction
  intro hlt
  have hN : (redNbhd (ind c i) V v).Nodup := nodup_filter _ _ hV
  have noi : ∀ x ∈ redNbhd (ind c i) V v, ∀ y ∈ redNbhd (ind c i) V v, x ≠ y → c x y ≠ i := by
    intro x hx y hy hxy hc
    obtain ⟨hxV, hxv, hcx⟩ := mem_nbhd hx
    obtain ⟨hyV, hyv, hcy⟩ := mem_nbhd hy
    exact hno ⟨v, hv, x, hxV, y, hyV, fun h => hxv h.symm, fun h => hyv h.symm, hxy,
      by rw [hcx, hcy], by rw [hcx, hc]⟩
  rcases R33_le_6 (ind c ((i + 1) % 3)) (ind_symm hs _) _ hN (by omega) with
    ⟨S, hSN, hSl, hSn, hSc⟩ | ⟨S, hSN, hSl, hSn, hSc⟩
  · obtain ⟨x, y, z, rfl, hxy, hxz, hyz⟩ := three_of_len hSn hSl
    have hx := (mem_nbhd (hSN x (by simp))).1
    have hy := (mem_nbhd (hSN y (by simp))).1
    have hz := (mem_nbhd (hSN z (by simp))).1
    have e1 := hSc x (by simp) y (by simp) hxy
    have e2 := hSc x (by simp) z (by simp) hxz
    have e3 := hSc y (by simp) z (by simp) hyz
    simp [ind] at e1 e2 e3
    exact hno ⟨x, hx, y, hy, z, hz, hxy, hxz, hyz, by rw [e1, e2], by rw [e1, e3]⟩
  · obtain ⟨x, y, z, rfl, hxy, hxz, hyz⟩ := three_of_len hSn hSl
    have mx := hSN x (by simp); have my := hSN y (by simp); have mz := hSN z (by simp)
    have e1 := hSc x (by simp) y (by simp) hxy
    have e2 := hSc x (by simp) z (by simp) hxz
    have e3 := hSc y (by simp) z (by simp) hyz
    simp [ind] at e1 e2 e3
    have f1 := noi x mx y my hxy
    have f2 := noi x mx z mz hxz
    have f3 := noi y my z mz hyz
    have r1 := hr x y; have r2 := hr x z; have r3 := hr y z
    exact hno ⟨x, (mem_nbhd mx).1, y, (mem_nbhd my).1, z, (mem_nbhd mz).1, hxy, hxz, hyz,
      by omega, by omega⟩

/-- stopnie w trzech kolorach sumują się do liczby pozostałych wierzchołków -/
theorem split3 (c : Nat → Nat → Nat) (hr : Range3 c) (V : List Nat) (v : Nat) :
    (redNbhd (ind c 0) V v).length + (redNbhd (ind c 1) V v).length + (redNbhd (ind c 2) V v).length
      = (V.filter (fun x => x != v)).length := by
  induction V with
  | nil => rfl
  | cons a W ih =>
    unfold redNbhd at ih ⊢
    simp only [List.filter_cons]
    by_cases hav : a = v
    · subst hav; simp_all
    · have h3 := hr v a
      have hne : (a != v) = true := by simp [hav]
      rcases (show c v a = 0 ∨ c v a = 1 ∨ c v a = 2 by omega) with h | h | h <;>
        simp [hne, ind, h] at ih ⊢ <;> omega

/-- regularność: na 16 wierzchołkach każdy stopień w każdym kolorze to 5 -/
theorem regular16 (c : Nat → Nat → Nat) (hs : Symm3 c) (hr : Range3 c) (V : List Nat) (hV : V.Nodup)
    (hl : V.length = 16) (hno : ¬ MonoTri c V) (v : Nat) (hv : v ∈ V) (i : Nat) (hi : i < 3) :
    (redNbhd (ind c i) V v).length = 5 := by
  have h0 := deg3_le_5 c hs hr V hV hno v hv 0 (by omega)
  have h1 := deg3_le_5 c hs hr V hV hno v hv 1 (by omega)
  have h2 := deg3_le_5 c hs hr V hV hno v hv 2 (by omega)
  have hsum := split3 c hr V v
  have ho := len_others V hV v hv
  rcases (show i = 0 ∨ i = 1 ∨ i = 2 by omega) with rfl | rfl | rfl <;> omega

/-- R(3,3,3) ≤ 17: na 17 wierzchołkach zawsze jest jednokolorowy trójkąt -/
theorem R333_le_17 (c : Nat → Nat → Nat) (hs : Symm3 c) (hr : Range3 c) (V : List Nat) (hV : V.Nodup)
    (hl : 17 ≤ V.length) : MonoTri c V := by
  apply Classical.byContradiction
  intro hno
  match V, hl with
  | v :: W, hl =>
    have hv : v ∈ v :: W := by simp
    have h0 := deg3_le_5 c hs hr _ hV hno v hv 0 (by omega)
    have h1 := deg3_le_5 c hs hr _ hV hno v hv 1 (by omega)
    have h2 := deg3_le_5 c hs hr _ hV hno v hv 2 (by omega)
    have hsum := split3 c hr (v :: W) v
    have ho := len_others (v :: W) hV v hv
    omega

/-- przekolorowanie krawędzi {u,v} na kolor j -/
def recolor (c : Nat → Nat → Nat) (u v j : Nat) (x y : Nat) : Nat :=
  if (x = u ∧ y = v) ∨ (x = v ∧ y = u) then j else c x y

theorem recolor_symm {c : Nat → Nat → Nat} (hs : Symm3 c) (u v j : Nat) : Symm3 (recolor c u v j) := by
  intro x y
  unfold recolor
  by_cases h1 : x = u ∧ y = v
  · have : y = v ∧ x = u := ⟨h1.2, h1.1⟩
    simp [h1, this]
  · by_cases h2 : x = v ∧ y = u
    · have : y = u ∧ x = v := ⟨h2.2, h2.1⟩
      simp [h2, this]
    · have h3 : ¬ (y = u ∧ x = v) := fun ⟨a, b⟩ => h2 ⟨b, a⟩
      have h4 : ¬ (y = v ∧ x = u) := fun ⟨a, b⟩ => h1 ⟨b, a⟩
      simp [h1, h2, h3, h4, hs x y]

theorem recolor_range {c : Nat → Nat → Nat} (hr : Range3 c) (u v j : Nat) (hj : j < 3) :
    Range3 (recolor c u v j) := by
  intro x y; unfold recolor; split
  · exact hj
  · exact hr x y

/-- przekolorowanie na inny kolor to odwrócenie krawędzi we wskaźniku starego koloru -/
theorem ind_recolor {c : Nat → Nat → Nat} (hs : Symm3 c) (u v j : Nat) (hj : j ≠ c u v) :
    ind (recolor c u v j) (c u v) = flip (ind c (c u v)) u v := by
  funext x y
  unfold ind recolor flip
  by_cases h1 : x = u ∧ y = v
  · obtain ⟨rfl, rfl⟩ := h1; simp [hj]
  · by_cases h2 : x = v ∧ y = u
    · obtain ⟨rfl, rfl⟩ := h2; simp [hj, hs x y]
    · simp [h1, h2]

/-- **trzy kolory, ładunek zero ⇒ zamrożenie**: w każdym dobrym 3-kolorowaniu K16 przekolorowanie dowolnej
    jednej krawędzi na inny kolor tworzy jednokolorowy trójkąt -/
theorem K16_frozen (c : Nat → Nat → Nat) (hs : Symm3 c) (hr : Range3 c) (V : List Nat) (hV : V.Nodup)
    (hl : V.length = 16) (hno : ¬ MonoTri c V) (u v : Nat) (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v)
    (j : Nat) (hj3 : j < 3) (hj : j ≠ c u v) : MonoTri (recolor c u v j) V := by
  apply Classical.byContradiction
  intro hno'
  have d := regular16 c hs hr V hV hl hno u hu (c u v) (hr u v)
  have d' := regular16 (recolor c u v j) (recolor_symm hs u v j) (recolor_range hr u v j hj3) V hV hl hno'
    u hu (c u v) (hr u v)
  rw [ind_recolor hs u v j hj] at d'
  have f := (rdeg_flip (ind c (c u v)) u v huv V hV hv).1 (by simp [ind])
  omega

/-- świadek R(3,3,3) > 16: kolor pary {x,y} = log(x ⊕ y) mod 3 w GF(16) -/
def gfTab : List Nat := [0, 0, 1, 1, 2, 2, 2, 1, 0, 2, 0, 1, 0, 1, 2, 0]
def gf16 (x y : Nat) : Nat := gfTab.getD (x ^^^ y) 0

def chkTri (c : Nat → Nat → Nat) (n : Nat) : Bool :=
  (List.range n).all fun x => (List.range n).all fun y => (List.range n).all fun z =>
    x == y || x == z || y == z || !(c x y == c x z && c x y == c y z)

theorem gf16_chk : chkTri gf16 16 = true := by decide +kernel

theorem gf16_symm : Symm3 gf16 := by
  intro x y; unfold gf16; rw [Nat.xor_comm]

theorem gf16_range : Range3 gf16 := by
  intro x y
  unfold gf16
  generalize x ^^^ y = d
  have key : ∀ d, d < 16 → gfTab.getD d 0 < 3 := by decide
  rcases (show d < 16 ∨ 16 ≤ d by omega) with h | h
  · exact key d h
  · have : gfTab[d]? = none := List.getElem?_eq_none (by simp [gfTab]; omega)
    simp [List.getD, this]

theorem gf16_good : ¬ MonoTri gf16 (List.range 16) := by
  intro ⟨x, hx, y, hy, z, hz, hxy, hxz, hyz, e1, e2⟩
  have := gf16_chk
  simp only [chkTri, List.all_eq_true, List.mem_range] at this
  have := this x (List.mem_range.mp hx) y (List.mem_range.mp hy) z (List.mem_range.mp hz)
  simp [hxy, hxz, hyz, e1] at this
  exact this (e1.symm.trans e2)

/-- R(3,3,3) = 17 -/
theorem R333_eq_17 :
    (∀ c, Symm3 c → Range3 c → ∀ V : List Nat, V.Nodup → 17 ≤ V.length → MonoTri c V) ∧
    (∃ c, Symm3 c ∧ Range3 c ∧ ¬ MonoTri c (List.range 16)) :=
  ⟨R333_le_17, gf16, gf16_symm, gf16_range, gf16_good⟩

/-- wniosek: świadek GF(16) jest izolowany (każde jednokrawędziowe przekolorowanie psuje go) -/
theorem gf16_isolated (u v : Nat) (hu : u < 16) (hv : v < 16) (huv : u ≠ v) (j : Nat) (hj3 : j < 3)
    (hj : j ≠ gf16 u v) : MonoTri (recolor gf16 u v j) (List.range 16) :=
  K16_frozen gf16 gf16_symm gf16_range _ List.nodup_range (by simp) gf16_good u v
    (List.mem_range.mpr hu) (List.mem_range.mpr hv) huv j hj3 hj

end RamseyCore
